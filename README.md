# InsightEngine

Autonomous financial reconciliation system for enterprise-grade audit and discrepancy investigation.

## Architecture
- **Performance Layer:** Fine-tuned SLM (Llama-3.2-3B or Phi-4) for strict financial schema extraction
- **Logic Layer:** LangGraph cyclic agentic orchestration
- **Integration Layer:** MCP servers (SQL, Slack/Email, Memory)
- **Observability:** LangSmith tracing

## State Diagram

```mermaid
graph TD
    START --> Extractor
    Extractor --> Auditor
    Auditor -->|discrepancy| Investigator
    Auditor -->|no discrepancy| END
    Investigator --> END
    Extractor -->|low confidence| Extractor
```

## Setup
- Python 3.12+
- PostgreSQL (pgvector enabled)
- Install requirements: `pip install -r requirements.txt`
- Seed DB: `psql -f data/mock_database_seed.sql`
- Generate synthetic invoices: `python models/finetune.py`

## Run
- Orchestrate: `python agents/graph.py`

## Benchmarking
- See `benchmark_results.md`

## Reliability
- See `RELIABILITY.md`
