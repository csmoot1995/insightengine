"""
Agent B: Auditor
Queries SQL MCP for expected spend and compares to extracted invoice.
"""
from mcp.sql_server import query_expected_spend

def auditor_agent(invoice):
    expected = query_expected_spend(invoice.vendor_name, invoice.billing_period)
    discrepancy = abs(invoice.total_gross_amount - expected['expected_monthly_cost']) > 1e-2
    return discrepancy, expected
