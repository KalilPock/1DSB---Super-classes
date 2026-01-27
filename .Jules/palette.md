# Palette's Journal

## 2024-05-22 - Lead Source Tracking & Navigation Flow
**Learning:** When implementing lead source tracking via WhatsApp links, always use `target="_blank"`. This ensures the user remains on the landing page (the conversion funnel) while opening the chat in a new tab. Without it, the "back" navigation experience can be jarring, especially if the URL parameters were dynamically modified.
**Action:** Always add `target="_blank"` and `rel="noopener noreferrer"` to external conversion links (WhatsApp, Calendar, etc.).
