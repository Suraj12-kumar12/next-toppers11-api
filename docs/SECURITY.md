# Security baseline

- Never commit `.env`, Firebase service-account JSON, access tokens, or user data.
- Verify Firebase ID tokens on every protected request.
- Configure `ADMIN_UIDS` with Firebase Authentication UIDs, not display names.
- Restrict CORS to the production website origin.
- Add rate limiting, structured audit logs, secret rotation and monitoring before production.
- Keep public catalog metadata separate from entitlement checks and protected playback.
- Do not expose provider tokens or upstream private URLs to clients.
