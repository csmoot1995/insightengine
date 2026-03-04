"""
Fine-tunes Llama-3.2-3B (4-bit QLoRA) for strict JSON extraction using Unsloth.
"""
import torch
from unsloth import UnslothTrainer
from transformers import AutoTokenizer
from datasets import load_dataset

MODEL_NAME = "unsloth/llama-3-3b"
DATA_PATH = "data/invoice_dataset.jsonl"
OUTPUT_DIR = "models/llama3b_invoice_adapter"

PROMPT_TEMPLATE = (
    "You are a financial extraction engine.\n"
    "Extract structured invoice data from the OCR text.\n"
    "Output STRICT JSON only.\n\n"
    "OCR TEXT:\n{input}\n\nJSON:\n"
)

trainer = UnslothTrainer(
    model_name=MODEL_NAME,
    output_dir=OUTPUT_DIR,
    quantization="4bit",
    lora_r=16,
    lora_alpha=32,
    max_seq_length=2048,
    bf16=torch.cuda.is_available(),
    target_modules=["q_proj", "v_proj", "k_proj", "o_proj"],
    learning_rate=2e-4,
    num_epochs=3,
    gradient_accumulation_steps=8,
)

def preprocess(example):
    return {
        "prompt": PROMPT_TEMPLATE.format(input=example["input"]),
        "completion": example["output"]
    }

def main():
    dataset = load_dataset("json", data_files=DATA_PATH)["train"].map(preprocess)
    tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)
    trainer.train(dataset, tokenizer)
    trainer.save_adapter()
    print("Training complete. Adapter weights saved.")

if __name__ == "__main__":
    main()
