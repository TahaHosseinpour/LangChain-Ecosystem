"""LangGraph agent for generating and publishing a post to Telegram.

Workflow:
    1. get_idea     -> pick a random viral idea.
    2. write_post   -> write the post text based on the idea (LLM or template).
    3. human_review -> ask the user for approval in the terminal (Human-in-the-loop).
    4. publish      -> if approved, publish the post to Telegram.
"""

import os
import sys
from typing import TypedDict

# Ensure UTF-8 output in the Windows terminal (for correct Persian rendering)
try:
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stdin.reconfigure(encoding="utf-8")
except (AttributeError, ValueError):
    pass

from dotenv import load_dotenv
from langgraph.checkpoint.memory import MemorySaver
from langgraph.graph import END, StateGraph
from langgraph.types import Command, interrupt

from telegram_tool import publish_to_telegram
from viral_ideas import get_viral_idea

load_dotenv()


# ---------------------------------------------------------------------------
# State definition (shared between nodes)
# ---------------------------------------------------------------------------
class PostState(TypedDict):
    idea: str          # selected idea
    post_text: str     # final post text
    approved: bool      # did the user approve?
    published: bool     # was it published?
    result: str        # result message


# ---------------------------------------------------------------------------
# Node 1: pick a viral idea
# ---------------------------------------------------------------------------
def get_idea_node(state: PostState) -> dict:
    idea = get_viral_idea()
    print(f"\n💡 ایده‌ی انتخاب‌شده: {idea}")
    return {"idea": idea}


# ---------------------------------------------------------------------------
# Node 2: write the post text
# ---------------------------------------------------------------------------
def write_post_node(state: PostState) -> dict:
    idea = state["idea"]
    post_text = _generate_post_text(idea)
    print("\n📝 متن پست آماده شد.")
    return {"post_text": post_text}


def _generate_post_text(idea: str) -> str:
    """Generate the post text with an LLM; fall back to a template if no key."""
    api_key = os.getenv("OPENAI_API_KEY", "")

    if api_key:
        try:
            from langchain_openai import ChatOpenAI

            model_name = os.getenv("OPENAI_MODEL", "gpt-4o-mini")
            base_url = os.getenv("OPENAI_BASE_URL") or None  # optional custom base URL
            llm = ChatOpenAI(
                model=model_name,
                temperature=0.8,
                base_url=base_url,
                api_key=api_key,
            )

            prompt = (
                "تو یک کپی‌رایتر حرفه‌ای برای شبکه‌های اجتماعی هستی. "
                "بر اساس ایده‌ی زیر یک پست جذاب و وایرال به زبان فارسی برای تلگرام بنویس. "
                "پست باید یک قلاب (hook) قوی در خط اول، چند نکته‌ی کاربردی، "
                "و یک دعوت به اقدام در پایان داشته باشد. از ایموجی مناسب و چند هشتگ استفاده کن.\n\n"
                f"ایده: {idea}"
            )
            response = llm.invoke(prompt)
            return response.content.strip()
        except Exception as exc:  # noqa: BLE001
            print(f"⚠️ خطا در استفاده از LLM ({exc}). از قالب آماده استفاده می‌شود.")

    # Ready-made template (used when the LLM is not available)
    return (
        f"🔥 {idea}\n\n"
        "در این پست به نکات کلیدی این موضوع می‌پردازیم:\n"
        "✅ نکته‌ی اول را اینجا بنویس\n"
        "✅ نکته‌ی دوم را اینجا بنویس\n"
        "✅ نکته‌ی سوم را اینجا بنویس\n\n"
        "👇 نظر تو چیه؟ در کامنت‌ها بنویس!\n\n"
        "#محتوا #یادگیری #رشد"
    )


# ---------------------------------------------------------------------------
# Node 3: human approval (Human-in-the-loop) — pauses via interrupt
# ---------------------------------------------------------------------------
def human_review_node(state: PostState) -> dict:
    # Graph execution pauses here until the user's decision (from the terminal).
    decision = interrupt({"post_text": state["post_text"]})
    approved = str(decision).strip().lower() in ("y", "yes", "بله", "تایید", "ok")
    return {"approved": approved}


def route_after_review(state: PostState) -> str:
    """Route after approval: publish or cancel."""
    return "publish" if state.get("approved") else "cancel"


# ---------------------------------------------------------------------------
# Node 4: publish to Telegram
# ---------------------------------------------------------------------------
def publish_node(state: PostState) -> dict:
    result = publish_to_telegram(state["post_text"])
    if result.get("ok"):
        print("\n✅ پست با موفقیت در تلگرام منتشر شد!")
        return {"published": True, "result": "منتشر شد"}
    print(f"\n❌ خطا در انتشار: {result.get('error')}")
    return {"published": False, "result": f"خطا: {result.get('error')}"}


def cancel_node(state: PostState) -> dict:
    print("\n🚫 انتشار توسط کاربر لغو شد.")
    return {"published": False, "result": "لغو شد توسط کاربر"}


# ---------------------------------------------------------------------------
# Build the graph
# ---------------------------------------------------------------------------
def build_graph():
    graph = StateGraph(PostState)

    graph.add_node("get_idea", get_idea_node)
    graph.add_node("write_post", write_post_node)
    graph.add_node("human_review", human_review_node)
    graph.add_node("publish", publish_node)
    graph.add_node("cancel", cancel_node)

    graph.set_entry_point("get_idea")
    graph.add_edge("get_idea", "write_post")
    graph.add_edge("write_post", "human_review")
    graph.add_conditional_edges(
        "human_review",
        route_after_review,
        {"publish": "publish", "cancel": "cancel"},
    )
    graph.add_edge("publish", END)
    graph.add_edge("cancel", END)

    # A checkpointer is required for interrupt/resume to work.
    return graph.compile(checkpointer=MemorySaver())


# ---------------------------------------------------------------------------
# Run the agent in the terminal
# ---------------------------------------------------------------------------
def main():
    app = build_graph()
    config = {"configurable": {"thread_id": "post-session-1"}}

    print("=" * 55)
    print("🤖 ایجنت تولید و انتشار پست تلگرام (LangGraph)")
    print("=" * 55)

    # Run the graph until it reaches the human-approval point (interrupt)
    app.invoke({}, config=config)

    # Show the post text and get approval from the user in the terminal
    state = app.get_state(config)
    post_text = state.values.get("post_text", "")

    print("\n" + "-" * 55)
    print("📄 پیش‌نمایش پست:")
    print("-" * 55)
    print(post_text)
    print("-" * 55)

    answer = input("\n❓ این پست در تلگرام منتشر شود؟ (y/n): ")

    # Resume graph execution with the user's answer
    app.invoke(Command(resume=answer), config=config)


if __name__ == "__main__":
    main()
