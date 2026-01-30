## 2024-05-22 - Context-Aware Marketing Links
**Learning:** Adding `data-context` to contact links allows for lightweight attribution without backend logic. Users value knowing "where" the lead came from (e.g., "Origin: Footer") directly in the message.
**Action:** When implementing contact buttons, always add a `data-context` attribute and a script to append this context to the message.

## 2024-05-22 - URL Parameter Verification
**Learning:** When verifying URL parameters in tests, standard `unquote` might not handle `+` as space correctly if the URL was constructed with `+`.
**Action:** Use `urllib.parse.unquote_plus` when verifying query parameters that may contain spaces.
