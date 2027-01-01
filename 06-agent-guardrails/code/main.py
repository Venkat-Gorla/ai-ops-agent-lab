"""
uv run code/main.py
"""

from ops_agent import create_agent

agent = create_agent()


def main() -> None:
    response = agent(
        "Investigate the current operational status of the payment-api service. "
        "Provide any relevant findings."
    )
    print(response)


if __name__ == "__main__":
    main()
