---
name: launch-readiness
description: Check whether an app is a "system" and not only an "app" before launch or before growth – security pre-launch checks (exposed secrets, open admin panel, login rate limit, leaking error messages), forced logout / session revocation, and the 15 scaling concepts (CDN, rate limiting, indexing, idempotency, observability, caching, load balancing, horizontal scaling, replication, queues, sharding, consistent hashing, eventual consistency, microservices, circuit breakers) with "when do I need it". Report first, change nothing without approval. Use when the user says "ready to launch", "before go-live", "scale", "system design check", "force logout", "logout all devices", "JWT secret leaked", "جاهز للإطلاق", "قبل ما أطلق", "15 مفهوم", "تسجيل خروج إجباري", "Go-Live-Check".
---

# Launch Readiness (report → prioritise → approve → change → verify)

Sources: OWASP ASVS / Cheat Sheets (authentication, session management, error handling, rate limiting), RFC 6585 (429), RFC 9110 (Retry-After), public system-design literature. Wording is our own.

## Rules

1. **Report first.** For every item: status (ok / missing / not relevant yet), evidence (`file:line`, command output), risk, effort. No code change before the user approves the plan.
2. **Only test what you own.** Security checks run against the user's own app/server, never third-party sites.
3. **Right time, not all at once.** "Day 1" items are mandatory before launch; "growth" and "large scale" items are only proposed when the evidence (traffic, data size, team) says so. Never recommend microservices or sharding for a small app.
4. **Numbers are measured or labelled.** Before/after for every change you claim (query time, response time, test result). No invented benchmarks.

## A. Security pre-launch (always, Day 1)

| # | Check | Safe answer | Typical fix |
|---|---|---|---|
| A1 | Secrets file reachable? (`/.env`, `/.git/config`, `backup.sql`, `*.db` over HTTP; secrets in repo/history; keys in frontend bundle) | 404/403, nothing in git history or bundle | move to env/secret manager, `.gitignore`, `.dockerignore`, rotate exposed keys |
| A2 | Admin panel reachable without login / with default password? | login required, default password forced to change, 2FA for admins | auth on every admin route, forced password change, 2FA |
| A3 | Login rate limit? (repeat wrong password 20×) | 429 / lockout after N attempts, per account **and** per IP/global | server-side limiter, `Retry-After`, works with >1 instance |
| A4 | Error message leaks internals? (stack trace, SQL, file paths, "user does not exist") | generic message to the user, details only in server log with request id | central error handler, same message for wrong user/password |

Plus: input validation at every boundary, parameterised SQL only, HTTPS, security headers, dependency CVE scan.

## B. Forced logout / session revocation

Problem: a stateless token (JWT) stays valid until it expires – deleting a user or changing a password does not log out open devices.

Pattern (versioned tokens):
1. `users.token_version` (default 0) + one global version (DB/Redis/setting, default 0).
2. On login put both versions into the token/session.
3. On **every** request compare token versions with current ones (+ user still active). Mismatch → 401 / back to login.
4. Logout one user everywhere: `token_version += 1` (also on password change, role change, deactivation). Logout everybody (secret leaked): increment global version **and** rotate the signing secret.
5. High traffic: cache the versions (Redis) with short TTL, invalidate on change.

Server-side sessions (e.g. Streamlit `session_state`, Flask session) need the same check: store the version in the session, compare against the DB on each run.

## C. The 15 concepts – when do I need them?

**Day 1 (cheap, before launch):**
- **CDN / static assets** – images, fonts, JS from an edge with long cache + hashed names; images in display size.
- **Rate limiting** – login, sign-up, password reset, anything that costs money (AI/SMS/email); 429 + `Retry-After`; per user / per IP.
- **Indexing** – index columns you filter/join/sort by; check with `EXPLAIN` / `EXPLAIN QUERY PLAN`; drop unused indexes (they slow writes).
- **Idempotency** – payments, orders, invoices, bookings, sending messages: idempotency key stored with the result; retry returns the first result. Disabling the button is not enough.
- **Observability** – structured logs with request id, error tracking, p95 latency per endpoint, one alert for error spikes, one for slowness.

**Growth (thousands of users, real load):**
- **Caching** – repeated expensive reads with expiry + invalidation on change.
- **Load balancing** – 2+ instances with health checks; first remove in-memory sessions, local files, duplicate cron jobs.
- **Horizontal scaling** – stateless instances + autoscaling; the database becomes the bottleneck next.
- **Replication** – read replicas / failover; **not** a backup (deletes replicate too) → keep point-in-time backups.
- **Message queues** – slow work (email, PDFs, media, external APIs) in background jobs with retries + dead-letter queue.

**Large scale (big data, several teams):**
- **Sharding** – only after index, cache, replicas and a bigger server; pick the shard key early.
- **Consistent hashing** – when nodes are added/removed; avoid `hash % N`.
- **Eventual consistency** – fine for feeds/stats, **never** for money, stock or permissions.
- **Microservices** – start with a well-structured monolith with clean module boundaries.
- **Circuit breakers** – every external call gets timeout + limited retries + breaker + fallback.

## Workflow

1. Detect stack, deployment (single instance?), database, external calls.
2. Run A1–A4 against the user's own app (local or staging). Collect evidence.
3. Check B: can a deactivated user / changed password still use an open session?
4. Go through C, mark each item Day-1 / growth / large-scale with "needed now?" and evidence.
5. Output a table: item · status · evidence · risk · effort · proposal. Ask for approval.
6. Implement approved items with tests (failing test first), re-measure, show before/after.

## Report template

```
Launch readiness – <app> – <date>
A Security:   A1 … A4  (ok / missing + evidence)
B Sessions:   revocation works? (test: deactivate user while logged in)
C Day 1:      CDN · rate limit · indexes · idempotency · observability
C Later:      only items with evidence of need
Plan (needs approval): 1. … 2. …
```
