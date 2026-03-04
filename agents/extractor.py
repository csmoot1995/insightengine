"""
Agent A: Extractor
Uses fine-tuned SLM for invoice extraction.
Retries once if validation fails.
"""
from models.inference import run_inference
from models.finetune import Invoice

def extractor_agent(model, ocr_text):
    invoice, valid = run_inference(model, ocr_text)
    if not valid:
        # Retry once
        invoice, valid = run_inference(model, ocr_text)
    return invoice, valid
