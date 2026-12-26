# HTTP Status Codes I Actually Use

- 200 OK, 201 Created, 204 No Content for successful requests.
- 400 Bad Request for malformed input, 401 unauthenticated, 403 authenticated but not allowed.
- 404 Not Found, 409 Conflict (duplicate), 422 validation failed, 429 too many requests.
- 500 is a server bug; log it with enough context to reproduce.

Returning 200 with an error body breaks clients, caches, and monitoring.
