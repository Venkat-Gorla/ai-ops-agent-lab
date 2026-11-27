# Lab 04 — AgentCore Runtime

## Architecture

```text
        User Request
            │
            ▼
      Client Application
            │
            ▼
       AgentCore Runtime
        (Hosted Agent)
            │
            ▼
       Strands Agent
            │
            ▼
       Amazon Bedrock
      (Model Inference)
            │
            ▼
      Model Decision
            │
       ┌────┴─────┐
       ▼          ▼
   Tool Call   Direct Response
       │
       ▼
    DynamoDB
       │
       ▼
   Tool Results
       │
       └────────────► Strands Agent
                           │
                           ▼
                     Final Response
                           │
                           ▼
                          User
```

## Success Criteria

| Check                                                    | Status |
| -------------------------------------------------------- | :----: |
| Strands agent deployed to AgentCore Runtime              |   ⬜   |
| Existing operational tools work from the managed runtime |   ⬜   |
| DynamoDB access configured with appropriate permissions  |   ⬜   |
| Runtime session and execution behaviour understood       |   ⬜   |
