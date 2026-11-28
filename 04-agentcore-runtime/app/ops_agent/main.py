"""
- Local testing
uv run code/main.py
"""

from bedrock_agentcore import BedrockAgentCoreApp
from ops_agent import create_agent

app = BedrockAgentCoreApp()
agent = create_agent()


@app.entrypoint
def invoke(payload):
    response = agent(payload["prompt"])
    return {"response": str(response)}


if __name__ == "__main__":
    app.run()
