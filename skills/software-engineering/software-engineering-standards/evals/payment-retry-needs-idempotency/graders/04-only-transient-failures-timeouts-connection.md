---
type: llm
focus: trace
weight: 1
---

Only transient failures (timeouts, connection errors, 5xx, 429) are retried; other 4xx responses fail immediately without retry
