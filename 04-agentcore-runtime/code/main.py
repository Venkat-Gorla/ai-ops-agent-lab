"""
- Local testing
uv run code/main.py
"""

from bedrock_agentcore import BedrockAgentCoreApp

app = BedrockAgentCoreApp()


@app.entrypoint
def invoke(payload):
    return {"message": "AgentCore Runtime is ready."}


if __name__ == "__main__":
    app.run()
