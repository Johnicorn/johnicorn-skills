---
paths:
  - "**/wrangler.*"
  - "**/functions/**"
  - "**/_routes.json"
  - "**/_headers"
---
# Cloudflare Pages and Workers — path rule (jcorn-flow)
Dated platform facts (2026-11 / 2026-12). Re-check them before you rely on them.

- **A Pages deploy replaces the WHOLE site** — one build script per site that assembles the full payload.
- **A Pages Function that handles only POST answers 404 to GET;** prove it exists with OPTIONS.
- **`wrangler pages deploy` looks for functions in the `functions/` folder of the cwd;** without `_routes.json`, middleware runs for every address.
- **A custom-domain zone rewrites HTML** — compare payloads on the `pages.dev` address.
- **The edge cache can serve the old file:** check three addresses (base, `?v=`, `<id>.pages.dev`); one edge can still return the old file 20–30 s after publishing.
- **The first GET right after a deploy measures the transition window (~20–30 s), not the version:** judge after ~30 s or over several measurements. Before publishing, do not request a cacheable file without `?v=` (it warms the old one). For a freshly redirected domain use DoH / `curl --resolve`. The object's own cache (10 min) is not the edge cache.
- **A Workers 404 with HIT is not proof of an edge cache** — control with a fresh UUID path.
- **Pages without `404.html` answers 200 with the home page for an unknown address** — check the target before a path-preserving redirect. With `404.html` in the root you get 404 at any depth, also under middleware (paths from the root). When removing a project, replace the DNS record BEFORE deleting the project.
- **Cloudflare cron `1` = Sunday** — write `SUN` / `MON`.
- **Bot Fight Mode injects a script:** a strict CSP needs a nonce; check a 304-cached page in the same browser context; on the free plan Bot Fight Mode cannot be switched on without the JavaScript detections API (400, code 10400).
- **A zone HSTS setting replaces the page's own HSTS header** with its own max-age.
- **Python urllib without a User-Agent gets 403 and follows redirects** — use curl for status checks.
- **A deployed Worker can be older than git** — compare before deploying.
- **PBKDF2 with 100,000 iterations exceeds the Workers 10 ms CPU limit.**

Background: the laws in the jcorn-flow plugin (`laws/`).
