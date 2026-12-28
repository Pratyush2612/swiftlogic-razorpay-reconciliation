# SwiftLogic AI — Razorpay Reconciliation Bot

Daily settlement matching for Indian businesses. Syncs Razorpay payments, reconciles against internal orders, generates Excel reports, and emails summaries.

## Demo Login

- **Email:** `ops@swiftlogic.ai`
- **Password:** `demo1234`

(Same credentials as other SwiftLogic demos.)

## Quick Start

```bash
python -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate
pip install -r requirements.txt
python seed_demo.py        # optional demo data
python run.py
```

Open http://127.0.0.1:8000 — you'll be redirected to the login page.

## Environment

Copy `.env.example` to `.env` and fill in:

- `RAZORPAY_KEY_ID` / `RAZORPAY_KEY_SECRET` — for live sync
- `SMTP_*` — for email delivery
- `SESSION_SECRET` — change in production
- `DEMO_EMAIL` / `DEMO_PASSWORD` — override demo credentials if desired

Without Razorpay keys the app runs in **Demo Mode** (seed data only).

## Features

- Session-based login (demo credentials)
- Manual sync + reconcile
- Excel download of mismatches
- Email settlement summary
- Demo mode when keys are absent

Built by SwiftLogic AI.
