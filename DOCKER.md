# Docker

## Build & Run

```bash
# Build image
docker build -t razorpay-recon .

# Run (demo mode)
docker run -p 8000:8000 razorpay-recon

# Or with docker-compose
docker-compose up --build
```

Open http://localhost:8000

## With real Razorpay keys

Create a `.env` file:

```
RAZORPAY_KEY_ID=rzp_live_xxxx
RAZORPAY_KEY_SECRET=your_secret
SMTP_USER=your@gmail.com
SMTP_PASSWORD=app_password
```

Then:

```bash
docker-compose up --build
```

## Production notes

- SQLite is used by default (fine for demos).
- For production, switch `DATABASE_URL` to Postgres and add a postgres service in `docker-compose.yml`.
- The `reports/` volume persists Excel files.
- Remove the `RUN python seed_demo.py` line in the Dockerfile if you don't want demo data on every build.
