# Codebase Overview (High Level)

This repository is a **shared sample codebase** for the U-Next Cursor Training programme (Day 1–3). It simulates a small **Retail/CPG analytics and e-commerce service** — synthetic data and modules only, not real client code.

## What it does

At a high level, the codebase has two main concerns:

### 1. Sales analytics & forecasting pipeline

Raw sales and promotion records are ingested and normalized, then fed into a baseline demand-forecasting model. Forecasts power an external client dashboard.

```
raw records → data_ingestion → normalized records → baseline_forecast → client dashboard
```

Key modules: `data_ingestion.py`, `baseline_forecast.py`, `shared_utils.py`.

### 2. E-commerce purchase flow

A simple shopping flow covers cart management, checkout, payments, and user lookup — standing in for a typical retail backend.

Key modules: `cart.py`, `checkout.py`, `payments.py`, `users.py`, `auth/session.py`.

## Training purpose

Several modules are **UAT-locked** (must not be changed during early exercises). Others are intentionally editable for practice:

- **users.py** — safe to extend
- **invoicing.py** — legacy, undocumented (exploration exercises)
- **buggy_service.py** — planted bugs (debugging exercises)
- **lint_errors_demo.py** / **messy_validation.py** — lint and refactor targets

The repo also includes docs (`docs/architecture.md`, `docs/api_reference.md`), tests, a skeleton `.cursorrules`, and a CI workflow for trainees to complete.

## One-line summary

A synthetic retail analytics service that ingests sales data, forecasts demand, and implements a basic e-commerce checkout flow — used as hands-on material for learning Cursor.
