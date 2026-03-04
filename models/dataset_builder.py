"""
Generates 200 synthetic invoices with noisy OCR for SLM fine-tuning.
Output: data/invoice_dataset.jsonl
"""
import os
import json
import random
from faker import Faker
from pydantic import BaseModel
from typing import List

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

fake = Faker()
def corrupt_text(text):
    # Introduce OCR-like noise
    text = list(text)
    for i in range(len(text)):
        if random.random() < 0.03:
            text[i] = random.choice('abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789')
        if random.random() < 0.02:
            text[i] = text[i] + ' '
    return ''.join(text)

def build_invoice(discrepant=False):
    vendor = fake.company()
    tax_id = fake.bothify(text='??########')
    invoice_number = fake.bothify(text='INV-#####')
    billing_period = fake.date_between('-2y', 'today').strftime('%Y-%m')
    currency = random.choice(['USD', 'EUR', 'GBP'])
    n_items = random.randint(1, 12)
    tax_rate = random.uniform(0.05, 0.25)
    line_items = []
    total_net = 0
    for _ in range(n_items):
        qty = round(random.uniform(1, 20), 2)
        price = round(random.uniform(5, 500), 2)
        net = round(qty * price, 2)
        # Occasionally drop decimal
        if random.random() < 0.05:
            price = int(price)
            net = int(net)
        line_items.append(LineItem(
            description=fake.bs(),
            quantity=qty,
            unit_price=price,
            net_amount=net
        ))
        total_net += net
    tax = round(total_net * tax_rate, 2)
    gross = round(total_net + tax, 2)
    if discrepant:
        gross += random.uniform(1, 50)  # introduce subtle inconsistency
    return Invoice(
        vendor_name=vendor,
        tax_id=tax_id,
        invoice_number=invoice_number,
        billing_period=billing_period,
        currency=currency,
        total_net_amount=total_net,
        total_tax_amount=tax,
        total_gross_amount=gross,
        line_items=line_items
    )

def main():
    os.makedirs('data', exist_ok=True)
    out_path = 'data/invoice_dataset.jsonl'
    n = 200
    n_discrepant = int(n * 0.15)
    n_noisy = int(n * 0.2)
    with open(out_path, 'w') as f:
        for i in range(n):
            discrepant = i < n_discrepant
            invoice = build_invoice(discrepant)
            ocr_text = f"Vendor: {invoice.vendor_name}\nTax ID: {invoice.tax_id}\nInvoice #: {invoice.invoice_number}\nPeriod: {invoice.billing_period}\nCurrency: {invoice.currency}\n" + \
                "\n".join([f"{li.description}: {li.quantity} x {li.unit_price} = {li.net_amount}" for li in invoice.line_items]) + \
                f"\nTotal Net: {invoice.total_net_amount}\nTotal Tax: {invoice.total_tax_amount}\nTotal Gross: {invoice.total_gross_amount}"
            if i < n_noisy:
                ocr_text = corrupt_text(ocr_text)
            record = {
                "input": ocr_text,
                "output": invoice.model_dump_json()
            }
            f.write(json.dumps(record) + '\n')
    print(f"Generated {n} synthetic invoices with noise and discrepancies.")

if __name__ == '__main__':
    main()
