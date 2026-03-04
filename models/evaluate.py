"""
Evaluates model outputs for JSON validity, field accuracy, and line item structure.
"""
import json
from pydantic import BaseModel, ValidationError
from typing import List
from tqdm import tqdm

class LineItem(BaseModel):
    description: str
    quantity: float
    unit_price: float
    net_amount: float

class Invoice(BaseModel):
    vendor_name: str
    tax_id: str
    invoice_number: str
    billing_period: str
    currency: str
    total_net_amount: float
    total_tax_amount: float
    total_gross_amount: float
    line_items: List[LineItem]

NUMERIC_TOL = 0.01

def compare_invoices(pred, gold):
    field_acc = 0
    total_fields = 7
    # String fields
    for field in ["vendor_name", "tax_id", "invoice_number", "billing_period", "currency"]:
        if getattr(pred, field) == getattr(gold, field):
            field_acc += 1
    # Numeric fields
    for field in ["total_net_amount", "total_tax_amount", "total_gross_amount"]:
        if abs(getattr(pred, field) - getattr(gold, field)) <= NUMERIC_TOL:
            field_acc += 1
    # Line items
    line_item_match = (
        len(pred.line_items) == len(gold.line_items) and
        all(
            pred.line_items[i].description == gold.line_items[i].description and
            abs(pred.line_items[i].quantity - gold.line_items[i].quantity) <= NUMERIC_TOL and
            abs(pred.line_items[i].unit_price - gold.line_items[i].unit_price) <= NUMERIC_TOL and
            abs(pred.line_items[i].net_amount - gold.line_items[i].net_amount) <= NUMERIC_TOL
            for i in range(len(pred.line_items))
        )
    )
    return field_acc / total_fields, line_item_match

def main():
    # Load gold and predictions
    with open('data/invoice_dataset.jsonl') as f:
        gold_data = [json.loads(line) for line in f]
    with open('data/predictions.jsonl') as f:
        pred_data = [json.loads(line) for line in f]
    assert len(gold_data) == len(pred_data)
    valid_json = 0
    field_acc_sum = 0
    line_item_match_sum = 0
    for gold, pred in tqdm(zip(gold_data, pred_data), total=len(gold_data)):
        try:
            pred_obj = Invoice.model_validate_json(pred["output"])
            valid_json += 1
        except (ValidationError, json.JSONDecodeError):
            continue
        gold_obj = Invoice.model_validate_json(gold["output"])
        field_acc, line_item_match = compare_invoices(pred_obj, gold_obj)
        field_acc_sum += field_acc
        line_item_match_sum += int(line_item_match)
    n = len(gold_data)
    print(f"JSON Validity: {valid_json/n*100:.2f}%")
    print(f"Field Accuracy: {field_acc_sum/valid_json*100:.2f}%")
    print(f"Line Item Match: {line_item_match_sum/valid_json*100:.2f}%")

if __name__ == "__main__":
    main()
