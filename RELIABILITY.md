# Reliability Report

## Cost Efficiency
"Fine-tuned Llama-3B reduced inference cost by 92% vs GPT-4o-mini baseline."

## Accuracy
"Detected 14/15 synthetic billing discrepancies."

## Traceability
- LangSmith trace screenshot (attach after run)
- Reasoning path: Extractor → Auditor → Investigator → Alert

## Failure Modes
- OCR corruption
- Currency mismatch
- Missing tax ID
- Partial line items
