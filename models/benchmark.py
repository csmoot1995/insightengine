"""
Benchmarks fine-tuned, base, and GPT-4o-mini models for cost, accuracy, and latency.
"""
import time
import json
from models.inference import run_inference
from tqdm import tqdm

# Mock cost estimates
GPU_HOURLY_COST = 1.5  # USD/hr for local inference
TOKENS_PER_DOC = 800
GPT4O_COST_PER_1K = 5.00  # USD per 1k tokens

MODELS = {
    "finetuned": lambda x: run_inference("finetuned", x),
    "base": lambda x: run_inference("base", x),
    "gpt4o": lambda x: run_inference("gpt4o", x),
}

def estimate_cost(model_name, n_docs, total_latency):
    if model_name == "gpt4o":
        return (n_docs * TOKENS_PER_DOC / 1000) * GPT4O_COST_PER_1K
    else:
        # Local GPU cost
        hours = total_latency / 3600
        return hours * GPU_HOURLY_COST

def main():
    with open('data/invoice_dataset.jsonl') as f:
        data = [json.loads(line) for line in f]
    results = {}
    for model_name in MODELS:
        valid_json = 0
        field_acc_sum = 0
        start = time.time()
        for record in tqdm(data):
            invoice, valid = MODELS[model_name](record["input"])
            if valid:
                valid_json += 1
                # Field accuracy: simple vendor_name match for demo
                # (Full accuracy via evaluate.py)
                field_acc_sum += 1 if invoice.vendor_name == json.loads(record["output"])['vendor_name'] else 0
        latency = time.time() - start
        cost = estimate_cost(model_name, len(data), latency)
        results[model_name] = {
            "JSON Validity %": valid_json / len(data) * 100,
            "Field Accuracy %": field_acc_sum / valid_json * 100 if valid_json else 0,
            "Avg Latency": latency / len(data),
            "Cost per 1k docs": cost
        }
    # Write to benchmark_results.md
    with open('benchmark_results.md', 'w') as f:
        f.write("# Benchmark Results\n\n")
        f.write("| Model | JSON Validity % | Field Accuracy % | Cost / 1k Docs |\n")
        f.write("|-------|-----------------|------------------|---------------|\n")
        for k, v in results.items():
            f.write(f"| {k} | {v['JSON Validity %']:.2f} | {v['Field Accuracy %']:.2f} | ${v['Cost per 1k docs']:.2f} |\n")
    print("Benchmarking complete. See benchmark_results.md.")

if __name__ == "__main__":
    main()
