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

- [ ] Parse and reconstruct OpenTelemetry traces.
- [ ] Analyze model calls, tool execution and latency.
- [ ] Examine operational metrics and failures.
- [ ] Produce reports.
