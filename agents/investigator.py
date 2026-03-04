"""
Agent C: Investigator
Queries usage logs, determines if overage is justified, triggers alert if not.
"""
from mcp.sql_server import query_usage_logs
from mcp.slack_server import send_alert

def investigator_agent(invoice, expected):
    logs = query_usage_logs(invoice.vendor_name, invoice.billing_period)
    justified = any('spike' in log['notes'].lower() for log in logs)
    status = 'explained' if justified else 'unjustified'
    if not justified:
        send_alert(invoice, expected, status)
    return status
