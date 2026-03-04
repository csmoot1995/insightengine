"""
SQL MCP server: PostgreSQL read-only queries for subscriptions and usage logs.
"""
import psycopg2

def query_expected_spend(vendor_name, billing_period):
    conn = psycopg2.connect(dbname='insight', user='readonly', password='readonly')
    cur = conn.cursor()
    cur.execute("SELECT expected_monthly_cost, currency FROM subscriptions WHERE vendor_name=%s AND billing_period=%s", (vendor_name, billing_period))
    row = cur.fetchone()
    conn.close()
    return {'expected_monthly_cost': row[0], 'currency': row[1]} if row else {'expected_monthly_cost': 0, 'currency': 'USD'}

def query_usage_logs(vendor_name, billing_period):
    conn = psycopg2.connect(dbname='insight', user='readonly', password='readonly')
    cur = conn.cursor()
    cur.execute("SELECT usage_type, usage_amount, notes FROM usage_logs WHERE vendor_name=%s AND billing_period=%s", (vendor_name, billing_period))
    logs = [{'usage_type': r[0], 'usage_amount': r[1], 'notes': r[2]} for r in cur.fetchall()]
    conn.close()
    return logs
