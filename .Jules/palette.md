## 2025-05-18 - Verifying URL Parameters
**Learning:** When verifying JavaScript-generated URLs (using `URLSearchParams`) with Python, remember that spaces are encoded as `+`. Use `urllib.parse.unquote_plus` instead of `unquote` to correctly decode and assert expected values.
**Action:** Use `unquote_plus` in future verification scripts checking `wa.me` or query parameters.
