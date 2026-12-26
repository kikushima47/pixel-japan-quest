# Pixel Japan Quest — link hub

English RPG-style link hub and mini travel guide for the Instagram account
[@pixel_japan_quest](https://www.instagram.com/pixel_japan_quest/).
Built as a static site for GitHub Pages (no build step).

Live: https://kikushima47.github.io/pixel-japan-quest/

## Pages

| File | Purpose |
| --- | --- |
| `index.html` | Hero / status bar, Quest Map (spot directory with Google Maps links), Travel Gear & Tickets prep checklist, mini guide cards, footer |
| `guides/ic-cards-and-trains.html` | Guide 01 — IC cards, fares, shinkansen, JR Pass, rush hour |
| `guides/best-time-to-visit-shrines.html` | Guide 02 — Senso-ji / Fushimi Inari / Meiji Jingu timing + seasons |
| `guides/cash-and-convenience-stores.html` | Guide 03 — cash, ATMs, conbini food and services |
| `about.html` | About the account, editorial policy, contact (Instagram DM) |
| `affiliate-disclosure.html` | Affiliate disclosure (states plainly that no affiliate links are live yet) |
| `privacy.html` | Simple privacy policy (static site, GitHub Pages hosting) |
| `assets/style.css` | GBA menu-window design system, responsive |
| `assets/avatar.png` | Profile avatar (400px), `avatar-180.png` for apple-touch-icon |

## Adding the next spot (one row per reel)

1. Open `index.html`, find the block marked `<!-- ===== SPOT ENTRY TEMPLATE =====`.
2. Copy the `<article class="spot">…</article>` template.
3. Change `#02`, the spot name, the area and the tip.
4. Build the Maps link: take the place name and city, replace spaces with `+`:
   `https://www.google.com/maps/search/?api=1&query=PLACE+NAME+CITY`
5. Paste it at the top of the spot list, just above the previous newest row (the Quest Map is newest first), keeping the `spot--soon` placeholder row last (or replace that row and add a new placeholder below it).
6. Update `sitemap.xml` only when adding a new page, not for a new row.
7. Commit and push to `main`; GitHub Pages redeploys in about a minute.

## Adding an affiliate link

- Only in the **Travel Gear & Tickets** section (or a guide where a ticket is directly relevant).
- Replace the `▸ … partner link slot` line with a normal `<a>` and add `rel="sponsored noopener" target="_blank"`.
- Add (or keep) a short notice next to the link, and update `affiliate-disclosure.html`
  ("As of December 2026, this site does not yet contain active affiliate links" → the new status).

## Local preview

```bash
cd projects/pixel-japan-quest
python3 -m http.server 8000
# open http://localhost:8000/
```

## Deploy

Hosted from `main` branch, repository root. `.nojekyll` is present so no Jekyll processing.
