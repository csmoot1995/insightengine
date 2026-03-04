"""
Fine-tuning script for SLM (Llama-3.2-3B or Phi-4) using Unsloth.
Generates synthetic training data if SROIE not used.
"""
import os
from typing import List
from faker import Faker
from pydantic import BaseModel
import json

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

# Synthetic data generation
fake = Faker()
def generate_invoice(discrepant=False):
    vendor = fake.company()
    tax_id = fake.bothify(text='??########')
    invoice_number = fake.bothify(text='INV-#####')
    billing_period = fake.date_between('-2y', 'today').strftime('%Y-%m')
    currency = fake.random_element(['USD', 'EUR', 'GBP'])
    n_items = fake.random_int(1, 6)
    line_items = []
    total_net = 0
    for _ in range(n_items):
        qty = round(fake.random_number(digits=2), 2)
        price = round(fake.random_number(digits=3) / 100, 2)
        net = round(qty * price, 2)
        line_items.append(LineItem(
            description=fake.bs(),
            quantity=qty,
            unit_price=price,
            net_amount=net
        ))
        total_net += net
    tax = round(total_net * 0.2, 2)
    gross = round(total_net + tax, 2)
    if discrepant:
        gross += fake.random_int(1, 50)  # introduce discrepancy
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
    os.makedirs('data/synthetic_invoices', exist_ok=True)
    n = 100
    n_discrepant = int(n * 0.15)
    for i in range(n):
        discrepant = i < n_discrepant
        invoice = generate_invoice(discrepant)
        with open(f'data/synthetic_invoices/invoice_{i+1:03d}.json', 'w') as f:
            f.write(invoice.model_dump_json(indent=2))
        # For training: save OCR text (simulate)
        with open(f'data/synthetic_invoices/invoice_{i+1:03d}.txt', 'w') as f:
            f.write(f"Vendor: {invoice.vendor_name}\nTax ID: {invoice.tax_id}\nInvoice #: {invoice.invoice_number}\nPeriod: {invoice.billing_period}\nCurrency: {invoice.currency}\n" +
                    "\n".join([f"{li.description}: {li.quantity} x {li.unit_price} = {li.net_amount}" for li in invoice.line_items]) +
                    f"\nTotal Net: {invoice.total_net_amount}\nTotal Tax: {invoice.total_tax_amount}\nTotal Gross: {invoice.total_gross_amount}")
    print(f"Generated {n} synthetic invoices.")

if __name__ == '__main__':
    main()
