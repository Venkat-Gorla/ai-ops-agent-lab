"""
uv run code/main.py
"""

from strands import Agent

MODEL_ID = "apac.amazon.nova-lite-v1:0"

agent = Agent(
    model=MODEL_ID,
    callback_handler=None
)


def main() -> None:
    response = agent("What is an AI agent? Explain briefly.")
    print(response)


if __name__ == "__main__":
    main()
