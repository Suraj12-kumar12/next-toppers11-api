# Next Toppers API

Starter monorepo for a website and Flutter Android client backed by a Python FastAPI service. The official Next Toppers integration is an adapter interface only; no private endpoints, credentials, course media, or access-control bypasses are included.

## Repository layout

- `backend/` — FastAPI service, versioned routes, Firebase ID-token verification foundation, provider adapters, tests, and environment template.
- `website/` — React/Vite starter client.
- `android/` — Flutter starter client.
- `docs/` — API, security, and official-integration notes.

## Backend quick start

```bash
cd backend
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\\Scripts\\activate
pip install -r requirements.txt
cp .env.example .env
uvicorn app.main:app --reload
```

Open `http://localhost:8000/docs` and `http://localhost:8000/health`.

The default provider is a clearly labeled demo provider. Configure Firebase credentials and the admin UID allowlist before using protected routes. Never commit service-account JSON, API tokens, or `.env` files.

## Website

```bash
cd website
npm install
npm run dev
```

Set `VITE_API_BASE_URL` to the backend URL.

## Android

Install Flutter, run `flutter pub get`, configure Firebase for Android with FlutterFire, then:

```bash
flutter run --dart-define=API_BASE_URL=http://10.0.2.2:8000
```

Use your computer's LAN IP instead of `10.0.2.2` on a physical phone.

## Official integration requirements

Enable the Next Toppers adapter only after obtaining written authorization, official API documentation, and credentials from the provider. The adapter must follow documented endpoints, scopes, rate limits, and permitted playback flows. Do not scrape private endpoints or redistribute protected course videos.

## Implementation status

This is a starter, not a production deployment. Firestore progress persistence, complete login flows, admin catalog CRUD, integration contract tests, CI, and deployment configuration remain to be completed. See `docs/` for current contracts and security notes.