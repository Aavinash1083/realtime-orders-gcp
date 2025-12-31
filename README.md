# Real-Time Orders Pipeline (GCP + Python)

## Project Overview
This project demonstrates a real-time data pipeline using Python and Google Cloud Pub/Sub.

## Architecture
Producer (Python) → Pub/Sub Topic → Subscriber → BigQuery

## Tech Stack
- Python
- Google Pub/Sub
- Google Cloud SDK

## How it Works
1. Python producer publishes order events to Pub/Sub
2. Messages are consumed by a subscriber
3. Events are processed in real-time

## Key Learnings
- Pub/Sub is an event streaming service, not a queue
- Messages are delivered only to active subscribers
- gcloud pull is for snapshot debugging, not long-running consumption
