---
name: app-store-launch
description: Bring an Expo / React Native app (iPhone + Android, one codebase) into the Apple App Store and Google Play – Supabase login/data with Row Level Security, self-testing with mobile-mcp in simulator/emulator (telemetry off), Apple review pre-check (privacy policy 5.1.1(i), in-app account deletion 5.1.1(v), demo account 2.1), EAS build/submit, Google closed test (12 testers, 14 days for new personal developer accounts). Use when the user says "App Store", "Play Store", "iPhone app", "Android app", "publish my app", "eas submit", "App Review rejected", "تطبيق آيفون", "نزّل التطبيق على المتجر", "App veröffentlichen".
---

# App Store Launch (Expo → Supabase → test → review pre-check → EAS)

Works together with the `expo` plugin (official Expo skills). Wording is our own; facts from Apple App Review Guidelines, Google Play Console Help, Expo EAS docs, mobile-mcp README.

## Hard rules

- **Never claim the app is live.** `eas submit` only uploads; review and release happen in App Store Connect / Play Console.
- **No credentials in chat or code.** Use `eas login`, store credentials via EAS, `.env` in `.gitignore`. The Supabase **service-role key never goes into the app** – only into a server/Edge Function.
- **Ask before anything that costs money** (Apple Developer Program 99 USD/year, Google Play 25 USD once, paid Supabase/EAS plans).
- **mobile-mcp telemetry off:** run with `MOBILEMCP_DISABLE_TELEMETRY=1` (or `DO_NOT_TRACK=1`); it sends anonymous usage data to PostHog/Scarf otherwise. Needs a local iOS simulator (macOS) or Android emulator – not available in cloud sessions.
- Personal data in the app → DSGVO/GDPR: privacy policy, data processing agreements (Supabase region EU), deletion.

## Steps (report after each)

1. **Check machine:** Node LTS, Git, Expo account (`eas whoami`), Supabase project. Explain/install only what is missing.
2. **Build:** `npx create-expo-app` (TypeScript), implement the described app, one codebase.
3. **Supabase:** email/password auth, tables, **RLS enabled on every table** with policies per user; URL + publishable key in `.env`.
4. **Self-test:** mobile-mcp as MCP server (telemetry off), open every screen in simulator/emulator, report bugs with screenshot + `file:line`, fix, retest.
5. **Apple pre-check** – pass / open / blocker with `file:line`:
   - Privacy policy: public URL, linked in the app and in App Store Connect, lists what is collected (5.1.1(i)).
   - Account deletion inside the app (not only by email), deleting the Supabase user **and** their rows via a server-side Edge Function (5.1.1(v)).
   - Demo account with sample data for the reviewer, working right now (2.1).
   - No crash on start, no placeholder text or dead buttons, screenshots/description match the app.
   - Write the "Notes for review" text. Do not predict review duration or outcome.
6. **Build & upload:** `eas build:configure`, `eas build -p ios|android`, `eas submit`. Say which accounts are needed first.
7. **Google closed test** (personal accounts created after 13 Nov 2023): 12 testers opted in for 14 consecutive days before applying for production. Start early; checklist day 1–14; then apply for production access in Play Console.

## Account deletion – minimal design

Settings → "Konto löschen" → confirm dialog ("cannot be undone") → call Edge Function with the user's JWT → function verifies the user, deletes rows (or relies on `ON DELETE CASCADE`), deletes the auth user with the service role → app signs out → login screen. Test end-to-end: create account, create data, delete, verify nothing remains.

## Byblos notes

- Company apps for Byblos (e.g. employee app for the CRM) must not expose the CRM database directly; use an API with auth (see `api_server.py`) over VPN, never port forwarding.
- Store listings and texts: no customer names, no real data in screenshots.
