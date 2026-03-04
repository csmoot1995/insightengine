"""
Slack/Email MCP: Sends discrepancy summary to #finance-alerts.
"""
from slack_sdk import WebClient
import os

SLACK_TOKEN = os.getenv('SLACK_TOKEN')
CHANNEL = '#finance-alerts'

client = WebClient(token=SLACK_TOKEN)

def send_alert(invoice, expected, status):
    message = f"Vendor: {invoice.vendor_name}\nBilling Period: {invoice.billing_period}\nExpected: {expected['expected_monthly_cost']} {expected['currency']}\nActual: {invoice.total_gross_amount} {invoice.currency}\nDifference: {invoice.total_gross_amount - expected['expected_monthly_cost']}\nStatus: {status}"
    client.chat_postMessage(channel=CHANNEL, text=message)
