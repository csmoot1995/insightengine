-- Mock subscriptions
CREATE TABLE subscriptions (
    id SERIAL PRIMARY KEY,
    vendor_name VARCHAR(255),
    billing_period VARCHAR(32),
    subscription_tier VARCHAR(32),
    expected_monthly_cost NUMERIC(12,2),
    currency VARCHAR(8)
);

-- Mock usage logs
CREATE TABLE usage_logs (
    id SERIAL PRIMARY KEY,
    vendor_name VARCHAR(255),
    billing_period VARCHAR(32),
    usage_type VARCHAR(64),
    usage_amount NUMERIC(12,2),
    notes TEXT
);

-- Audit history
CREATE TABLE audit_history (
    id SERIAL PRIMARY KEY,
    vendor_name VARCHAR(255),
    billing_period VARCHAR(32),
    discrepancy BOOLEAN,
    status VARCHAR(32),
    details TEXT
);
