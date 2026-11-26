# Lab 03 — Local Agent

```
        User Request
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
  Operational Tools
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

> Execution environment: The Strands agent and operational tools run locally. Amazon Bedrock provides cloud-based model inference.
