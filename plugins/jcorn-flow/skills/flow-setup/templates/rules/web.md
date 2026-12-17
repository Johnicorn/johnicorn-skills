---
paths:
  - "**/*.css"
  - "**/*.html"
  - "**/*.astro"
  - "**/wrangler.*"
  - "**/tailwind.config.*"
---
# Web development and deployment — path rule (jcorn-flow)

- **Changes do not show in the browser → check the delivery layer (cache) first.** Compare what was actually LOADED (cache-bust) with the server response; they are two clients with two caches.
- `margin-inline: auto` on a grid child silently cancels stretch. Tailwind v4 `@import "tailwindcss"` without `source()` scans the whole repo.
- **A generic catch does not name the cause** ("network error"). Show the user neutral text; put the detail in the log.
- **Client pages share one subdomain** with a per-client path (certificate logs are public). Confirm "published" with a real form submission in a browser.
- **Check PDF layout in the PDF itself** (Chromium prints at about 800 px). Test a form's fallback path with a real network failure and your own localized error message.
- The client that creates an event declares the event's meaning version, not the server.
- **Put the anchor offset in one place:** `scroll-padding-top` on `html`, from the measured header height (`scroll-margin-top` doubles it). With `scroll-behavior: smooth`, `focus()` also scrolls smoothly — after a click, set a flag until `scrollend` (false `pointerenter`).
- **Cross-check a surprising browser measurement with a second instrument:** `getBoundingClientRect()` in an animation includes `transform`; `scrollY` does not show what the user sees; `img.naturalWidth` with `srcset` is divided by the density; `textContent` includes `script` / `style`.
- **For flexible content columns use `grid-template-columns: minmax(0, 1fr)`,** not `1fr`.
- **Do font-dependent measurements after `document.fonts.ready`.**
- **`text-wrap: pretty` does not guarantee no widows** — wrap the last words in a `span` with `nowrap`, not `&nbsp;`; track the new markup into the guards (phrase checks).
- **A CSS class name is global** — before adding or changing a class, `grep` the whole project (also JS templates). Your own class outside `@layer` beats Tailwind utilities (put yours in `@layer components`); Tailwind silently ignores a Tailwind class it did not generate.
- **Chromium does not hyphenate some languages** — `justify` then produces big gaps.
- **`Referrer-Policy: no-referrer` → a form POST arrives with `Origin: null`,** and your own CSRF check rejects it.

Background: the laws in the jcorn-flow plugin (`laws/`).
