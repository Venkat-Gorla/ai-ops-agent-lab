# Lab 06 - Agent Guardrails

## Architecture

```plaintext
                 User Request
                      │
                      ▼
                 Strands Agent
                      │
             ┌────────┴────────┐
             ▼                 ▼
      Input Guardrail     Agent Reasoning
             │                 │
             ▼                 ▼
    Bedrock Guardrails    Tool Invocation
                               │
                               ▼
                       AgentCore Gateway
                               │
                               ▼
                       AgentCore Policy
                               │
                       ┌───────┴───────┐
                       ▼               ▼
                    Allowed          Denied
                       │               │
                       ▼               ▼
                   Backend          Rejected
                    Tools            Action
                       │
                       ▼
                 Tool Response
                       │
                       ▼
                Output Guardrail
                       │
                       ▼
                 Bedrock Guardrails
                       │
                       ▼
                 Final Response
```

## Success Criteria

| Check                                    | Status |
| ---------------------------------------- | :----: |
| Amazon Bedrock Guardrails integrated     |   ⬜   |
| AgentCore Gateway configured with tools  |   ⬜   |
| AgentCore Policy implemented using Cedar |   ⬜   |
| Agent security controls demonstrated     |   ⬜   |
