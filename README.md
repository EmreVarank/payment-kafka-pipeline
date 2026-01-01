# Real-Time Payment Data Pipeline

This project demonstrates a real-time payment data pipeline inspired by fintech systems such as Trendyol Pay.

## Architecture
Producer (Python) → Kafka → Consumer (Python) → PostgreSQL (Data Warehouse)

## Tech Stack
- Python
- Apache Kafka
- PostgreSQL
- Docker & Docker Compose

## Features
- Real-time payment event streaming
- Kafka-based message ingestion
- Data persistence in a fact table (fact_payments)
- SQL-ready analytics (success rate, transaction volume)

## Sample Analytics

- SELECT status, COUNT(*) FROM fact_payments GROUP BY status;

## Use Case

- Simulates payment transaction ingestion and storage for analytical workloads.

## How to Run
```bash
docker compose up -d
python producer/producer.py
python consumer/consumer.py