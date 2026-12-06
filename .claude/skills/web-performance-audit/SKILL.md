---
name: web-performance-audit
description: Measure and improve the load speed of a website or web app before delivery, measure first and change nothing without approval. Covers images, video, fonts, JavaScript/CSS size, caching, compression, CDN, rendering strategy and third-party scripts, with a before/after report. Use when the user says "site is slow", "speed up the website", "page speed", "Core Web Vitals", "LCP/CLS/INP", "before you ship speed", "سرعة الموقع", "الموقع بطيء", "Ladezeit", or wants a performance check before handing a site to a client.
---

# Web Performance Audit (measure → plan → approve → change → re-measure)

Based on public guidance: web.dev Core Web Vitals (LCP, INP, CLS), Lighthouse, MDN Web Performance, MDN HTTP caching and compression.

## Hard rules

- **Read-only first.** No change to code, config, data, hosting or production settings before the user approves the plan.
- **No secrets, no paid services, no data to third parties** without explicit approval. Never load-test production or someone else's site.
- **Measure, don't promise.** No "100/100" or "x% faster" before measuring. Never fill an "after" value without a real measurement.
- **Same conditions before and after:** same build, device profile, network throttling, cache state (cold and warm), at least 2 runs.
- Speed never at the cost of correctness, privacy (consent for analytics), accessibility or payments.

## Step 1: Inventory and baseline (read-only)

1. Detect stack, versions, hosting, the critical pages/routes and the main template.
2. Baseline per critical page, mobile first: Lighthouse (or PageSpeed Insights for public URLs) with a slow profile (4x CPU slowdown, ~1.6 Mbps, ~150 ms RTT), plus desktop. Record LCP, CLS, INP/TBT, total transfer size, request count, first-screen bytes.
3. Save raw results (JSON/HTML reports, network waterfall) in `perf/before/`.
4. If the playwright skill or `scripts/shoot.py` is available, add full-page screenshots for a visual check.

## Step 2: Checklist — mark each item Applicable / Not applicable / Needs access, with evidence

**Images & media**
- Modern formats (WebP/AVIF) where supported; compare size and quality.
- Responsive images (`srcset`/`sizes`): phones must not download desktop-size images.
- Explicit `width`/`height` or `aspect-ratio` to prevent layout shift (CLS).
- Lazy-load images below the fold; never lazy-load the LCP image. Give the LCP resource early discovery (`fetchpriority="high"` or preload only if measured).
- Video: right codec/resolution/bitrate, light poster image, load on interaction, avoid heavy autoplay; SVGs cleaned and trusted.

**Fonts**
- WOFF2, only used weights, subsets that keep full Arabic/German glyph coverage (never break Arabic shaping), sensible `font-display` and fallback; self-host if the license allows.

**JavaScript & CSS**
- Remove unused dependencies (check dynamic imports and tests first); bundle analysis for large/duplicate modules; tree shaking.
- Code splitting per route; dynamic import for heavy features (maps, editors, charts).
- Minify JS/CSS/HTML in production; reduce render-blocking CSS (critical CSS only if it measurably helps); remove unused CSS carefully (dynamic states!).
- Reduce hydration/client JS where the framework allows (static/server rendering, server components).
- Defer non-critical third-party scripts (analytics, widgets, chat) — only after consent where required.

**Delivery**
- Brotli/Gzip for text responses; long `Cache-Control` for versioned static assets, private data never cached publicly.
- CDN for static assets if the audience is spread out; check cache hit ratio.
- Choose SSR/SSG/incremental regeneration per page; avoid loading all pages up front.
- `preconnect` only to 1–3 critical origins and `prefetch` only likely routes, if measured; remove unnecessary redirect chains (keep security redirects).
- `content-visibility` for long off-screen sections only if search, anchors and accessibility still work.

**Perceived speed (report separately from real speed)**
- Skeleton screens matching the final layout, no layout jumps. Do not count perceived-speed tricks as real load-time gains.

**Optional — native/hybrid mobile apps**
- Cold/warm start profiling, image decoding at display size with bounded caches, release-size analysis.

## Step 3: Plan for approval

Table sorted P0/P1/P2 by expected impact × confidence ÷ effort/risk:

| ID | Applies? | Evidence | Before | Proposed change | File/route | How to test | Risk & rollback | Cost |
|---|---|---|---|---|---|---|---|---|

Stop here and ask the user which items to implement.

## Step 4: Implement (after approval only)

One change or one small related group at a time, on a separate branch. Re-run functional, accessibility and security checks after each change.

## Step 5: Before/after report

Same conditions as the baseline. Save raw results in `perf/after/`. Report per item:

| ID | Before | After | Change | Notes |
|---|---|---|---|---|

State honestly what did **not** improve (e.g. "LCP unchanged") and list pending, unapproved items separately. If no suitable environment or field data was available, say so.
