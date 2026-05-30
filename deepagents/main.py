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
        result = agent.invoke({"messages": messages})

        # Keep the full conversation so the agent has memory across turns
        messages = result["messages"]
        print("\nAgent>", messages[-1].content)


if __name__ == "__main__":
    main()
