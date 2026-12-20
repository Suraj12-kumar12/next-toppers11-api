# Official integration

The Next Toppers adapter is intentionally a placeholder. Do not guess undocumented endpoints, replay private app traffic, bypass authentication, or extract protected media.

To complete integration, obtain from Next Toppers:
1. Written authorization and API documentation.
2. Approved base URL, authentication method, scopes and rate limits.
3. Permitted fields for course/batch/subject/lecture metadata.
4. Approved playback URL or SDK flow and its access rules.
5. Webhook/synchronization rules, if offered.

Then implement the documented mappings in `app/integrations/next_toppers.py`, add contract tests using approved test credentials, and keep credentials in server-side environment secrets. Do not enable `INTEGRATION_ENABLED` until these are configured and tested.
