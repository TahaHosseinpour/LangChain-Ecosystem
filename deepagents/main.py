"""Entry point: interactive terminal chat with the deep coding agent."""

from agent import build_agent
from config import WORKDIR


def main():
    agent = build_agent()
    messages = []

    print("=" * 55)
    print("🤖 Deep Coding Agent (deepagents)  —  type 'exit' to quit")
    print(f"📁 Working dir: {WORKDIR}")
    print("=" * 55)

    while True:
        try:
            user_input = input("\nYou> ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nBye 👋")
            break

        if user_input.lower() in ("exit", "quit", "q"):
            print("Bye 👋")
            break
        if not user_input:
            continue

        messages.append({"role": "user", "content": user_input})

        print("⏳ thinking...", flush=True)
        final_state = None
        seen = set()
        # Stream full state at each step so progress (tool calls) is visible
        for state in agent.stream({"messages": messages}, stream_mode="values"):
            final_state = state
            last = state["messages"][-1]
            for call in getattr(last, "tool_calls", None) or []:
                if call["id"] not in seen:
                    seen.add(call["id"])
                    print(f"  🔧 {call['name']}({call.get('args', {})})", flush=True)

        # Keep the full conversation so the agent has memory across turns
        messages = final_state["messages"]
        print("\nAgent>", messages[-1].content)


if __name__ == "__main__":
    main()
