# Benchmark Results

| Model           | JSON Validity % | Field Accuracy % | Cost / 1k Docs |
|-----------------|----------------|------------------|----------------|
| Fine-tuned 3B   |                |                  |                |
| Base 3B         |                |                  |                |
| GPT-4o-mini     |                |                  |                |

**Claim:** Fine-tuned 3B outperforms larger model on schema precision, ≥90% extraction accuracy, ≥90% cost reduction.

## Methodology
- 200 synthetic invoices
- 20% noisy OCR
- 15% subtle inconsistencies
- Strict Pydantic validation
- Cost measured via GPU and API pricing

## Results
(To be filled after benchmarking)
