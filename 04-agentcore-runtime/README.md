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

| Check                                                     | Status |
| --------------------------------------------------------- | :----: |
| Strands agent deployed and running on AgentCore Runtime   |   ✅   |
| Operational tools integrated with the managed runtime     |   ✅   |
| DynamoDB access secured through IAM permissions           |   ✅   |
| Runtime telemetry and observability capabilities explored |   ✅   |
