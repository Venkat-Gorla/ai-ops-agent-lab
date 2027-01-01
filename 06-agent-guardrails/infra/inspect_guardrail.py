"""
uv run infra/inspect_guardrail.py
"""

from pprint import pprint
import boto3

GUARDRAIL_ID = "yc1zk4r0eect"
GUARDRAIL_VERSION = "DRAFT"


def main() -> None:
    bedrock = boto3.client("bedrock")

    response = bedrock.get_guardrail(
        guardrailIdentifier=GUARDRAIL_ID,
        guardrailVersion=GUARDRAIL_VERSION,
    )

    response.pop("ResponseMetadata", None)
    pprint(response, sort_dicts=False)


if __name__ == "__main__":
    main()
