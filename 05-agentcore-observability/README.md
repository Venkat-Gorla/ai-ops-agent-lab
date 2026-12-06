# Lab 05 — AgentCore Observability

## Architecture

```text
             AgentCore Runtime
                    │
                    │ Telemetry
                    ▼
             Amazon CloudWatch
               (Log Group)
                    │
                    ▼
               Log Streams
                    │
                    ▼
             Observability Tool
             (Python + boto3)
                    │
             ┌──────┴──────┐
             ▼             ▼
         Discovery      Retrieval
             │             │
             └──────┬──────┘
                    │
                    ▼
              Telemetry Data
                    │
                    ▼
                Analysis
                    │
                    ▼
                 Reports
```

## Success Criteria

| Check                                                             | Status |
| ----------------------------------------------------------------- | :----: |
| Parse OpenTelemetry span events and reconstruct trace hierarchies |   ✅   |
| Analyze model calls, tool execution, and span latency             |   ✅   |
| Examine operational metrics across selected services              |   ✅   |
| Produce trace and metrics reports                                 |   ✅   |
