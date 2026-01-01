CREATE TABLE IF NOT EXISTS fact_payments (
    payment_id VARCHAR PRIMARY KEY,
    order_id VARCHAR,
    user_id VARCHAR,
    amount NUMERIC(10,2),
    currency VARCHAR(3),
    payment_method VARCHAR(50),
    status VARCHAR(20),
    event_time TIMESTAMP,
    processed_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
