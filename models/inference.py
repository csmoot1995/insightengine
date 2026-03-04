"""
Inference script for fine-tuned SLM and baseline model.
Strict Pydantic validation, JSON output only.
"""

import json
from pydantic import ValidationError
from models.finetune import Invoice

def run_inference(model_name, ocr_text: str):
    """
    Hardened inference: temperature=0, max_new_tokens=600, strict JSON validation, retry once if parsing fails, log malformed generations.
    """
    # Placeholder: Replace with actual model inference call
    def model_call(text):
        # Should call model with temperature=0, max_new_tokens=600
        # For demo, return output from gold
        return text  # Replace with actual model output

    output = model_call(ocr_text)
    try:
        invoice = Invoice.model_validate_json(output)
        return invoice, True
    except (ValidationError, json.JSONDecodeError):
        # Retry once
        output = model_call(ocr_text)
        try:
            invoice = Invoice.model_validate_json(output)
            return invoice, True
        except (ValidationError, json.JSONDecodeError):
            with open('data/malformed_generations.log', 'a') as logf:
                logf.write(f"Malformed output: {output}\n")
            return None, False
