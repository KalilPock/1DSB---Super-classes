## 2024-10-24 - Context-Aware Social Links
**Learning:** For static landing pages without backend analytics, encoding the UI context (e.g., "Hero CTA", "Footer") directly into the `text` parameter of social messaging links (WhatsApp) provides zero-config lead attribution that is visible to the business owner immediately upon contact.
**Action:** Use `data-context` attributes on all conversion elements and a small JS utility to dynamically inject this context into the destination URL, ensuring `encodeURIComponent` is used for safety.

## 2025-02-02 - Accessible Star Ratings
**Learning:** Unicode characters like stars (★) are often read inconsistently by screen readers. They should be treated as decorative images.
**Action:** Wrap unicode stars in a container with `role="img"` and a descriptive `aria-label`, and hide the characters themselves using `aria-hidden="true"`.
