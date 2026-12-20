# API

Base path: `/api/v1`

| Method | Endpoint | Access | Purpose |
|---|---|---|---|
| GET | `/courses` | Public | List catalog entries permitted for public display |
| GET | `/courses/{course_id}` | Public | Course details |
| GET | `/courses/{course_id}/subjects` | Public | Subject metadata |
| GET | `/users/me` | Firebase auth | Current authenticated user |
| GET | `/users/me/progress` | Firebase auth | Current user's progress |
| GET | `/admin/health` | Admin | Verify admin authorization |

Protected routes require `Authorization: Bearer <Firebase ID token>`. Public catalog visibility does not imply free access to course content or playback.
