## 2024-10-24 - Context-Aware Social Links
**Learning:** For static landing pages without backend analytics, encoding the UI context (e.g., "Hero CTA", "Footer") directly into the `text` parameter of social messaging links (WhatsApp) provides zero-config lead attribution that is visible to the business owner immediately upon contact.
**Action:** Use `data-context` attributes on all conversion elements and a small JS utility to dynamically inject this context into the destination URL, ensuring `encodeURIComponent` is used for safety.

## 2024-10-24 - Accessible Text-Based Star Ratings
**Learning:** Using Unicode characters (e.g., ★) for ratings is common but inaccessible to screen readers, which announce them as literal character names (e.g., "Black Star").
**Action:** Wrap the visual stars in a container with `role="img"` and a descriptive `aria-label` (e.g., "5 out of 5 stars"), and hide the actual text characters using `aria-hidden="true"`.
