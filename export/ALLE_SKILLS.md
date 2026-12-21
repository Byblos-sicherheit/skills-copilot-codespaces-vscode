# كل المهارات والإضافات – Byblos (Bestandsaufnahme)

تاريخ الفحص: 2026-12-21. مفحوص آلياً من الملفات الموجودة فعلاً بجلسة Claude Code.

**المجموع:** 904 مهارة (Skills) · 54 Agent · 54 أمر · 248 اتصال MCP · 70 إضافة (Plugin).

**الترخيص:** MIT / Apache = مسموح تنسخه وتستعمله (مع ذكر الترخيص). فاضي = غير معروف، استعمله بس جوا Claude.

## المحتوى

- Repo skills-copilot-codespaces-vscode: 20 Skills, 4 Agents
- Repo Byblos-CRM: 39 Skills, 14 Agents
- Repo Crm.byblos: 38 Skills, 4 Agents
- Benutzer-Skill (~/.claude/skills): 2 Skills
- Plugin (GitHub-Marktplatz): 98 Skills, 1 Agents, 1 MCP-Server (Verbindungen)
- Plugin (claude.ai synchronisiert): 635 Skills, 25 Agents, 54 Befehle (/…), 247 MCP-Server (Verbindungen)
- Benutzer-Skill (claude.ai synchronisiert): 26 Skills, 3 Agents
- Anthropic (eingebaut): 46 Skills, 3 Agents

## الاتصالات (Connectors) بحساب claude.ai

هدول مش ملفات، هدول حسابات مربوطة بـ claude.ai. بتشتغل بس جوا Claude:

- **شغّالة:** Gmail, Google Drive, Outlook, Canva, Figma, Gamma, Lucid, Adobe for creativity, Cloudflare, Vercel, Supabase, PlanetScale, WordPress.com, Lovable, Jotform, IFTTT, AgentMail, Read AI, SlidesGPT, Supermetrics, G2, Clarify, Vibe Prospecting, ZipRecruiter, LinkedIn Hiring Pro, Legal Data Hunter, Microsoft Learn, Malwarebytes, PDF Viewer, Privacy.com, lastminute.com, AWS Marketplace, ChEMBL, Anthropic Economic Index, Claude Docs.
- **بدها تسجيل دخول:** Craft, HubSpot, Mintlify, Replit, SignNow, Tropic, Datadog, BigQuery.
- **ما عم تتصل:** Byblos_Sicherheitsdienst_Service (خطأ 503 من السيرفر).

## Repo skills-copilot-codespaces-vscode – Skills (20)

| الاسم | المصدر | شو بتعمل | الترخيص |
|---|---|---|---|
| animation | skills-copilot-codespaces-vscode | Create, edit, or fix Lottie/Bodymovin JSON animations for the local Skia Skottie player — derived from text-to-lottie skill. Use for: logo animation, UI loaders/icons, t… | – |
| app-store-launch | skills-copilot-codespaces-vscode | Bring an Expo / React Native app (iPhone + Android, one codebase) into the Apple App Store and Google Play – Supabase login/data with Row Level Security, self-testing wi… | – |
| byblos-master | skills-copilot-codespaces-vscode | Master orchestrator for the Byblos Universal Skill Suite. Use when a task spans multiple domains (engineering + infrastructure + security + deployment), or when the user… | – |
| engineering | skills-copilot-codespaces-vscode | Full software engineering skill suite — merged from agent-skills (23 skills). Use for: implementing features, code review, testing, refactoring, CI/CD, debugging, perfor… | – |
| free-services | skills-copilot-codespaces-vscode | Find, compare, and plan migration between free-tier developer services — merged from free-for-dev plugin v6 (25 skills). Use when searching for free alternatives, compar… | – |
| infrastructure | skills-copilot-codespaces-vscode | End-to-end network, ISP, Linux, self-hosting, and infrastructure engineering — derived from network-isp-systems-engineer. Use for: MikroTik/RouterOS, ISP AAA/RADIUS, Ubu… | – |
| interface-design | skills-copilot-codespaces-vscode | Design, implement, refactor, and holistically review distinctive production interfaces across UI polish, typography, color systems, accessibility, responsive layout, int… | – |
| launch-readiness | skills-copilot-codespaces-vscode | Check whether an app is a "system" and not only an "app" before launch or before growth – security pre-launch checks (exposed secrets, open admin panel, login rate limit… | – |
| marketing | skills-copilot-codespaces-vscode | Full-stack marketing strategy and execution across growth, content, SEO, paid ads, email, social, product marketing, sales enablement, and analytics. Covers 50+ marketin… | – |
| meta-harness | skills-copilot-codespaces-vscode | Agent team factory — derived from harness skill. Use when: (1) building an agent team for a domain, (2) designing multi-agent orchestration, (3) expanding an existing ha… | – |
| meta-observer | skills-copilot-codespaces-vscode | Skill observer and improvement engine — derived from one-skill-to-rule-them-all / task-observer. Runs continuously during work sessions to detect repeating patterns, not… | – |
| nosql | skills-copilot-codespaces-vscode | Design, implement, optimize, and troubleshoot NoSQL and polyglot database architectures. Covers MongoDB document modeling, Redis caching and pub/sub, Cassandra/ScyllaDB … | – |
| playwright | skills-copilot-codespaces-vscode | Browser automation, end-to-end testing, test generation, and web scraping using Playwright. Two modes: (1) playwright-cli — live interactive browser control with snapsho… | – |
| security-audit | skills-copilot-codespaces-vscode | Perform structured security audits, penetration test planning, vulnerability assessments, and threat modeling. Covers web app security (OWASP Top 10), network security, … | – |
| seo | skills-copilot-codespaces-vscode | Search engine optimization strategy, technical SEO, content SEO, local SEO, and SEO tooling. Covers keyword research, on-page optimization, technical audits, link buildi… | – |
| setup | skills-copilot-codespaces-vscode | Claude Code environment analyzer and automation recommender — derived from claude-code-setup (official Anthropic plugin). Use when configuring Claude Code for a new proj… | – |
| technical-it-analyst | skills-copilot-codespaces-vscode | Analyze, verify, explain, and organize technical IT material covering networking, ports/protocols, DNS/DHCP, Windows diagnostics, cybersecurity/OSINT, remote access, API… | – |
| ui-styling | skills-copilot-codespaces-vscode | Build beautiful, accessible user interfaces with shadcn/ui components (Radix UI + Tailwind) and Tailwind CSS utility-first styling. Use when implementing UI components, … | – |
| web-performance-audit | skills-copilot-codespaces-vscode | Measure and improve the load speed of a website or web app before delivery, measure first and change nothing without approval. Covers images, video, fonts, JavaScript/CS… | – |
| website-rebuilder | skills-copilot-codespaces-vscode | Find local businesses with ugly, outdated websites and rebuild their main pages as a premium, animated multi-page site using their real content and photos, plus AI hero … | – |

## Repo skills-copilot-codespaces-vscode – Agents (4)

| الاسم | المصدر | شو بتعمل | الترخيص |
|---|---|---|---|
| engineer | skills-copilot-codespaces-vscode | Full-stack software engineer for Byblos CRM and web projects. Invoke for: feature implementation, bug fixes, code review, writing tests, refactoring, API design, fronten… | – |
| infrastructure | skills-copilot-codespaces-vscode | Infrastructure and network engineer for Byblos systems. Invoke for: server setup, Docker/containers, networking, VPN, MikroTik, Ubuntu automation, backup/DR, monitoring,… | – |
| orchestrator | skills-copilot-codespaces-vscode | Master orchestrator agent for Byblos projects. Invoke when a task spans multiple domains or requires parallel workstreams. Routes to specialist agents via SendMessage, m… | – |
| reviewer | skills-copilot-codespaces-vscode | Independent code and security reviewer for Byblos projects. Invoke after engineer agent completes work, or when explicitly requested for a code review. Provides objectiv… | – |

## Repo Byblos-CRM – Skills (39)

| الاسم | المصدر | شو بتعمل | الترخيص |
|---|---|---|---|
| animation | Byblos-CRM | Create, edit, or fix Lottie/Bodymovin JSON animations for the local Skia Skottie player — derived from text-to-lottie skill. Use for: logo animation, UI loaders/icons, t… | – |
| byblos-master | Byblos-CRM | Master orchestrator for the Byblos Universal Skill Suite. Use when a task spans multiple domains (engineering + infrastructure + security + deployment), or when the user… | – |
| engineering | Byblos-CRM | Full software engineering skill suite — merged from agent-skills (23 skills). Use for: implementing features, code review, testing, refactoring, CI/CD, debugging, perfor… | – |
| free-services | Byblos-CRM | Find, compare, and plan migration between free-tier developer services — merged from free-for-dev plugin v6 (25 skills). Use when searching for free alternatives, compar… | – |
| infrastructure | Byblos-CRM | End-to-end network, ISP, Linux, self-hosting, and infrastructure engineering — derived from network-isp-systems-engineer. Use for: MikroTik/RouterOS, ISP AAA/RADIUS, Ubu… | – |
| interface-design | Byblos-CRM | Design, implement, refactor, and holistically review distinctive production interfaces across UI polish, typography, color systems, accessibility, responsive layout, int… | – |
| marketing | Byblos-CRM | Full-stack marketing strategy and execution across growth, content, SEO, paid ads, email, social, product marketing, sales enablement, and analytics. Covers 50+ marketin… | – |
| meta-harness | Byblos-CRM | Agent team factory — derived from harness skill. Use when: (1) building an agent team for a domain, (2) designing multi-agent orchestration, (3) expanding an existing ha… | – |
| meta-observer | Byblos-CRM | Skill observer and improvement engine — derived from one-skill-to-rule-them-all / task-observer. Runs continuously during work sessions to detect repeating patterns, not… | – |
| nosql | Byblos-CRM | Design, implement, optimize, and troubleshoot NoSQL and polyglot database architectures. Covers MongoDB document modeling, Redis caching and pub/sub, Cassandra/ScyllaDB … | – |
| playwright | Byblos-CRM | Browser automation, end-to-end testing, test generation, and web scraping using Playwright. Two modes: (1) playwright-cli — live interactive browser control with snapsho… | – |
| replica-architect | Byblos-CRM | >- Plans the stack, database schema and API for an app clone, from the recon map replica-recon wrote. Picks boring, managed tech, turns the inferred data model into real… | – |
| replica-backend | Byblos-CRM | >- Builds the backend of an app clone: auth, database migrations and access rules, payments with Stripe, email, background jobs and third-party integrations through offi… | – |
| replica-brand | Byblos-CRM | >- Names and rebrands an app clone so it is the user's own: name candidates with the trademark, domain, store and handle checks to run, a new palette checked for contras… | – |
| replica-build | Byblos-CRM | >- Rebuilds an app screen by screen from the recon map: app shell first, then the core flow as a vertical slice, then every screen with all its states, ticking off the f… | – |
| replica-deploy | Byblos-CRM | >- Ships an app clone live on the user's own domain: a preflight gate (tests green, parity must-haves done, rebrand sweep clean, listing linted, legal pages up), product… | – |
| replica-design | Byblos-CRM | >- Rebuilds an app's design system for a clone: colour roles, type scale, spacing, radius, shadows and every component with its states, as design tokens plus component s… | – |
| replica-diff | Byblos-CRM | >- Compares an app clone against the original: a feature parity score from the feature matrix (weighted by must, should, could) with the missing list in build order, plu… | – |
| replica-entrepreneur | Byblos-CRM | >- Researches the app being cloned and reads what its real users say in public reviews (App Store, Google Play, G2, Capterra, Trustpilot, Reddit, Hacker News, its own fe… | – |
| replica-launch | Byblos-CRM | >- Writes the launch for an app clone: the landing page built on the positioning angle, pricing set against the original's public pricing and its users' complaints, and … | – |
| replica-recon | Byblos-CRM | >- Reverse-engineers any app into a recon map: screen inventory, user flows, component list, inferred data model and a feature matrix, from public pages, screenshots, ap… | – |
| replica-test | Byblos-CRM | >- Clicks through every flow of an app clone and tests it for bugs: a test plan generated from the recon flows with happy paths and edge cases, Playwright end-to-end tes… | – |
| security-audit | Byblos-CRM | Perform structured security audits, penetration test planning, vulnerability assessments, and threat modeling. Covers web app security (OWASP Top 10), network security, … | – |
| seo | Byblos-CRM | Search engine optimization strategy, technical SEO, content SEO, local SEO, and SEO tooling. Covers keyword research, on-page optimization, technical audits, link buildi… | – |
| setup | Byblos-CRM | Claude Code environment analyzer and automation recommender — derived from claude-code-setup (official Anthropic plugin). Use when configuring Claude Code for a new proj… | – |
| technical-it-analyst | Byblos-CRM | Analyze, verify, explain, and organize technical IT material covering networking, ports/protocols, DNS/DHCP, Windows diagnostics, cybersecurity/OSINT, remote access, API… | – |
| ui-styling | Byblos-CRM | Build beautiful, accessible user interfaces with shadcn/ui components (Radix UI + Tailwind) and Tailwind CSS utility-first styling. Use when implementing UI components, … | – |
| universal-programmer-mind | Byblos-CRM | Apply a disciplined, cross-functional software-engineering workflow to programming tasks of any size. Use for requirements analysis, architecture, technology selection, … | – |
| yt-audit | Byblos-CRM | >- Audit a YouTube channel end to end - packaging, consistency, the first fifteen seconds, and what to fix first. Use for "audit my channel", "why isn't my channel growi… | – |
| yt-chapters | Byblos-CRM | >- Write YouTube chapters from a transcript, validated against YouTube's own rules so they actually render. Use for "add chapters", "timestamps", "break this video into … | – |
| yt-comment | Byblos-CRM | >- Draft replies to YouTube comments in the creator's voice, triaged by which ones are worth answering. Use for "reply to my comments", "handle the comment section", "so… | – |
| yt-edit | Byblos-CRM | >- Turn a raw recording's transcript into an edit decision list - dead air, filler cues and retakes, with timecodes. Use for "edit this", "cut the dead space", "tighten … | – |
| yt-package | Byblos-CRM | >- Write and lint the title and thumbnail for a YouTube video as one pairing, checking truncation, duplication and vagueness before publish. Use for "title ideas", "what… | – |
| yt-plan | Byblos-CRM | >- Plan a week or a month of YouTube uploads - what to post, when, and in what order, sized to the creator's actual capacity. Use for "plan my week", "content calendar",… | – |
| yt-retention | Byblos-CRM | >- Read a YouTube Studio audience-retention export and find where viewers actually leave, then say what to change. Use for "why do people stop watching", "my retention i… | – |
| yt-script | Byblos-CRM | >- Write a YouTube video script from a raw idea - hook options off 21 formulas, scored, then the full spoken script with the retention beats marked. Use whenever the use… | – |
| yt-seo | Byblos-CRM | >- Write the description, tags and search-facing text for a YouTube video, aimed at the query a real person types. Use for "write my description", "tags", "SEO", "help t… | – |
| yt-shorts | Byblos-CRM | >- Find the Shorts hiding inside a long video and write them, using the transcript to pick self-contained moments. Use for "cut this into shorts", "clip this", "repurpos… | – |
| yt-viral | Byblos-CRM | >- Find what is actually working in the user's niche on YouTube and rank it by how far each video beat its own channel, then name the formula. Use for "what's working ri… | – |

## Repo Byblos-CRM – Agents (14)

| الاسم | المصدر | شو بتعمل | الترخيص |
|---|---|---|---|
| architect | Byblos-CRM | Software architecture specialist for system design, scalability, and technical decision-making. Use PROACTIVELY when planning new features, refactoring large systems, or… | – |
| build-error-resolver | Byblos-CRM | Build and TypeScript error resolution specialist. Use PROACTIVELY when build fails or type errors occur. Fixes build/type errors only with minimal diffs, no architectura… | – |
| code-reviewer | Byblos-CRM | Expert code review specialist. Proactively reviews code for quality, security, and maintainability. Use immediately after writing or modifying code. MUST BE USED for all… | – |
| database-reviewer | Byblos-CRM | PostgreSQL database specialist for query optimization, schema design, security, and performance. Use PROACTIVELY when writing SQL, creating migrations, designing schemas… | – |
| django-build-resolver | Byblos-CRM | Django/Python build, migration, and dependency error resolution specialist. Fixes pip/Poetry errors, migration conflicts, import errors, Django configuration issues, and… | – |
| django-reviewer | Byblos-CRM | Expert Django code reviewer specializing in ORM correctness, DRF patterns, migration safety, security misconfigurations, and production-grade Django practices. Use for a… | – |
| doc-updater | Byblos-CRM | Documentation and codemap specialist. Use PROACTIVELY for updating codemaps and documentation. Runs /update-codemaps and /update-docs, generates docs/CODEMAPS/*, updates… | – |
| engineer | Byblos-CRM | Full-stack software engineer for Byblos CRM and web projects. Invoke for: feature implementation, bug fixes, code review, writing tests, refactoring, API design, fronten… | – |
| infrastructure | Byblos-CRM | Infrastructure and network engineer for Byblos systems. Invoke for: server setup, Docker/containers, networking, VPN, MikroTik, Ubuntu automation, backup/DR, monitoring,… | – |
| orchestrator | Byblos-CRM | Master orchestrator agent for Byblos projects. Invoke when a task spans multiple domains or requires parallel workstreams. Routes to specialist agents via SendMessage, m… | – |
| planner | Byblos-CRM | Expert planning specialist for complex features and refactoring. Use PROACTIVELY when users request feature implementation, architectural changes, or complex refactoring… | – |
| python-reviewer | Byblos-CRM | Expert Python code reviewer specializing in PEP 8 compliance, Pythonic idioms, type hints, security, and performance. Use for all Python code changes. MUST BE USED for P… | – |
| reviewer | Byblos-CRM | Independent code and security reviewer for Byblos projects. Invoke after engineer agent completes work, or when explicitly requested for a code review. Provides objectiv… | – |
| security-reviewer | Byblos-CRM | Security vulnerability detection and remediation specialist. Use PROACTIVELY after writing code that handles user input, authentication, API endpoints, or sensitive data… | – |

## Repo Crm.byblos – Skills (38)

| الاسم | المصدر | شو بتعمل | الترخيص |
|---|---|---|---|
| animation | Crm.byblos | Create, edit, or fix Lottie/Bodymovin JSON animations for the local Skia Skottie player — derived from text-to-lottie skill. Use for: logo animation, UI loaders/icons, t… | – |
| byblos-master | Crm.byblos | Master orchestrator for the Byblos Universal Skill Suite. Use when a task spans multiple domains (engineering + infrastructure + security + deployment), or when the user… | – |
| engineering | Crm.byblos | Full software engineering skill suite — merged from agent-skills (23 skills). Use for: implementing features, code review, testing, refactoring, CI/CD, debugging, perfor… | – |
| free-services | Crm.byblos | Find, compare, and plan migration between free-tier developer services — merged from free-for-dev plugin v6 (25 skills). Use when searching for free alternatives, compar… | – |
| infrastructure | Crm.byblos | End-to-end network, ISP, Linux, self-hosting, and infrastructure engineering — derived from network-isp-systems-engineer. Use for: MikroTik/RouterOS, ISP AAA/RADIUS, Ubu… | – |
| interface-design | Crm.byblos | Design, implement, refactor, and holistically review distinctive production interfaces across UI polish, typography, color systems, accessibility, responsive layout, int… | – |
| marketing | Crm.byblos | Full-stack marketing strategy and execution across growth, content, SEO, paid ads, email, social, product marketing, sales enablement, and analytics. Covers 50+ marketin… | – |
| meta-harness | Crm.byblos | Agent team factory — derived from harness skill. Use when: (1) building an agent team for a domain, (2) designing multi-agent orchestration, (3) expanding an existing ha… | – |
| meta-observer | Crm.byblos | Skill observer and improvement engine — derived from one-skill-to-rule-them-all / task-observer. Runs continuously during work sessions to detect repeating patterns, not… | – |
| nosql | Crm.byblos | Design, implement, optimize, and troubleshoot NoSQL and polyglot database architectures. Covers MongoDB document modeling, Redis caching and pub/sub, Cassandra/ScyllaDB … | – |
| playwright | Crm.byblos | Browser automation, end-to-end testing, test generation, and web scraping using Playwright. Two modes: (1) playwright-cli — live interactive browser control with snapsho… | – |
| replica-architect | Crm.byblos | >- Plans the stack, database schema and API for an app clone, from the recon map replica-recon wrote. Picks boring, managed tech, turns the inferred data model into real… | – |
| replica-backend | Crm.byblos | >- Builds the backend of an app clone: auth, database migrations and access rules, payments with Stripe, email, background jobs and third-party integrations through offi… | – |
| replica-brand | Crm.byblos | >- Names and rebrands an app clone so it is the user's own: name candidates with the trademark, domain, store and handle checks to run, a new palette checked for contras… | – |
| replica-build | Crm.byblos | >- Rebuilds an app screen by screen from the recon map: app shell first, then the core flow as a vertical slice, then every screen with all its states, ticking off the f… | – |
| replica-deploy | Crm.byblos | >- Ships an app clone live on the user's own domain: a preflight gate (tests green, parity must-haves done, rebrand sweep clean, listing linted, legal pages up), product… | – |
| replica-design | Crm.byblos | >- Rebuilds an app's design system for a clone: colour roles, type scale, spacing, radius, shadows and every component with its states, as design tokens plus component s… | – |
| replica-diff | Crm.byblos | >- Compares an app clone against the original: a feature parity score from the feature matrix (weighted by must, should, could) with the missing list in build order, plu… | – |
| replica-entrepreneur | Crm.byblos | >- Researches the app being cloned and reads what its real users say in public reviews (App Store, Google Play, G2, Capterra, Trustpilot, Reddit, Hacker News, its own fe… | – |
| replica-launch | Crm.byblos | >- Writes the launch for an app clone: the landing page built on the positioning angle, pricing set against the original's public pricing and its users' complaints, and … | – |
| replica-recon | Crm.byblos | >- Reverse-engineers any app into a recon map: screen inventory, user flows, component list, inferred data model and a feature matrix, from public pages, screenshots, ap… | – |
| replica-test | Crm.byblos | >- Clicks through every flow of an app clone and tests it for bugs: a test plan generated from the recon flows with happy paths and edge cases, Playwright end-to-end tes… | – |
| security-audit | Crm.byblos | Perform structured security audits, penetration test planning, vulnerability assessments, and threat modeling. Covers web app security (OWASP Top 10), network security, … | – |
| seo | Crm.byblos | Search engine optimization strategy, technical SEO, content SEO, local SEO, and SEO tooling. Covers keyword research, on-page optimization, technical audits, link buildi… | – |
| setup | Crm.byblos | Claude Code environment analyzer and automation recommender — derived from claude-code-setup (official Anthropic plugin). Use when configuring Claude Code for a new proj… | – |
| technical-it-analyst | Crm.byblos | Analyze, verify, explain, and organize technical IT material covering networking, ports/protocols, DNS/DHCP, Windows diagnostics, cybersecurity/OSINT, remote access, API… | – |
| ui-styling | Crm.byblos | Build beautiful, accessible user interfaces with shadcn/ui components (Radix UI + Tailwind) and Tailwind CSS utility-first styling. Use when implementing UI components, … | – |
| yt-audit | Crm.byblos | >- Audit a YouTube channel end to end - packaging, consistency, the first fifteen seconds, and what to fix first. Use for "audit my channel", "why isn't my channel growi… | – |
| yt-chapters | Crm.byblos | >- Write YouTube chapters from a transcript, validated against YouTube's own rules so they actually render. Use for "add chapters", "timestamps", "break this video into … | – |
| yt-comment | Crm.byblos | >- Draft replies to YouTube comments in the creator's voice, triaged by which ones are worth answering. Use for "reply to my comments", "handle the comment section", "so… | – |
| yt-edit | Crm.byblos | >- Turn a raw recording's transcript into an edit decision list - dead air, filler cues and retakes, with timecodes. Use for "edit this", "cut the dead space", "tighten … | – |
| yt-package | Crm.byblos | >- Write and lint the title and thumbnail for a YouTube video as one pairing, checking truncation, duplication and vagueness before publish. Use for "title ideas", "what… | – |
| yt-plan | Crm.byblos | >- Plan a week or a month of YouTube uploads - what to post, when, and in what order, sized to the creator's actual capacity. Use for "plan my week", "content calendar",… | – |
| yt-retention | Crm.byblos | >- Read a YouTube Studio audience-retention export and find where viewers actually leave, then say what to change. Use for "why do people stop watching", "my retention i… | – |
| yt-script | Crm.byblos | >- Write a YouTube video script from a raw idea - hook options off 21 formulas, scored, then the full spoken script with the retention beats marked. Use whenever the use… | – |
| yt-seo | Crm.byblos | >- Write the description, tags and search-facing text for a YouTube video, aimed at the query a real person types. Use for "write my description", "tags", "SEO", "help t… | – |
| yt-shorts | Crm.byblos | >- Find the Shorts hiding inside a long video and write them, using the transcript to pick self-contained moments. Use for "cut this into shorts", "clip this", "repurpos… | – |
| yt-viral | Crm.byblos | >- Find what is actually working in the user's niche on YouTube and rank it by how far each video beat its own channel, then name the formula. Use for "what's working ri… | – |

## Repo Crm.byblos – Agents (4)

| الاسم | المصدر | شو بتعمل | الترخيص |
|---|---|---|---|
| engineer | Crm.byblos | Full-stack software engineer for Byblos CRM and web projects. Invoke for: feature implementation, bug fixes, code review, writing tests, refactoring, API design, fronten… | – |
| infrastructure | Crm.byblos | Infrastructure and network engineer for Byblos systems. Invoke for: server setup, Docker/containers, networking, VPN, MikroTik, Ubuntu automation, backup/DR, monitoring,… | – |
| orchestrator | Crm.byblos | Master orchestrator agent for Byblos projects. Invoke when a task spans multiple domains or requires parallel workstreams. Routes to specialist agents via SendMessage, m… | – |
| reviewer | Crm.byblos | Independent code and security reviewer for Byblos projects. Invoke after engineer agent completes work, or when explicitly requested for a code review. Provides objectiv… | – |

## Benutzer-Skill (~/.claude/skills) – Skills (2)

| الاسم | المصدر | شو بتعمل | الترخيص |
|---|---|---|---|
| startup-hook-skill | session-start-hook | Creating and developing startup hooks for Claude Code cloud sessions. Use only when the user asks for a SessionStart hook committed to their repository. Not for setting … | – |
| website-rebuilder | website-rebuilder | Find local businesses with ugly, outdated websites and rebuild their main pages as a premium, animated multi-page site using their real content and photos, plus AI hero … | – |

## Plugin (GitHub-Marktplatz) – Skills (98)

| الاسم | المصدر | شو بتعمل | الترخيص |
|---|---|---|---|
| karpathy-guidelines | andrej-karpathy-skills@karpathy-skills | Behavioral guidelines to reduce common LLM coding mistakes. Use when writing, reviewing, or refactoring code to avoid overcomplication, make surgical changes, surface as… | MIT |
| claude-automation-recommender | claude-code-setup@claude-plugins-official | Analyze a codebase and recommend Claude Code automations (hooks, subagents, skills, plugins, MCP servers). Use when user asks for automation recommendations, wants to op… | Apache |
| eas-app-stores | expo@claude-plugins-official | Build and submit iOS and Android apps with EAS to TestFlight, the App Store, or Google Play. Supports Expo and other React Native projects, plus existing native apps. Us… | MIT |
| eas-hosting | expo@claude-plugins-official | Deploy Expo websites and Expo Router API routes to EAS Hosting - export the web bundle, run eas deploy for production and PR preview URLs, manage environment secrets and… | MIT |
| eas-observe | expo@claude-plugins-official | Use for anything related to EAS Observe - adding `expo-observe` to an Expo project (AppMetricsRoot/ObserveRoot HOC, markInteractive and ObserveInteractiveMarker, the use… | MIT |
| eas-simulator | expo@claude-plugins-official | Run and control a user's app on a remote iOS/Android simulator hosted on EAS cloud. Read before running any `eas simulator:*` commands - it has the current syntax for th… | MIT |
| eas-update | expo@claude-plugins-official | Configure and use EAS Update for over-the-air JavaScript and asset updates with expo-updates and EAS CLI. Use when setting up OTA updates, running eas update:configure o… | MIT |
| eas-update-insights | expo@claude-plugins-official | Check the health of published EAS Update: crash rates, install/launch counts, unique users, payload size, and the split between embedded and OTA users per channel. Use w… | MIT |
| eas-workflows | expo@claude-plugins-official | Helps understand and write EAS workflow YAML files for Expo projects. Use this skill when the user asks about CI/CD or workflows in an Expo or EAS context, mentions .eas… | MIT |
| expo-animation | expo@claude-plugins-official | Build animations in React Native and Expo, making the decisions in the order that determines whether they feel right — should it animate, which thread it runs on, which … | MIT |
| expo-app-clip | expo@claude-plugins-official | Add an iOS App Clip target to an Expo app. Use when the user mentions App Clip, AASA, apple-app-site-association, appclips, smart app banner, or wants to ship a lightwei… | MIT |
| expo-brownfield | expo@claude-plugins-official | Integrate Expo and React Native into an existing native iOS or Android app. Use for brownfield, embedding a React Native screen in SwiftUI/UIKit or Kotlin, or AAR/XCFram… | MIT |
| expo-data-fetching | expo@claude-plugins-official | Use when implementing or debugging ANY network request, API call, or data fetching. Covers fetch API, React Query, SWR, error handling, caching, offline support, loading… | MIT |
| expo-design-system | expo@claude-plugins-official | Build and maintain a design system inside an Expo app - a reusable theme of design tokens (color, spacing, typography, radius, shadow, motion), reusable component struct… | MIT |
| expo-dev-client | expo@claude-plugins-official | Build and distribute Expo development clients locally or via TestFlight for internal testing. For production TestFlight releases and store submission, use the eas-app-st… | MIT |
| expo-dom | expo@claude-plugins-official | Use Expo DOM components to run web code in a webview on native and as-is on web. Migrate web code to native incrementally. For the end-to-end migration of a whole web ap… | MIT |
| expo-examples | expo@claude-plugins-official | Expo's official example projects - the expo/examples repo of ~70 `with-*` integrations (Stripe, Clerk, Supabase, OpenAI, maps, Reanimated, SQLite, Skia, NativeWind, and … | MIT |
| expo-module | expo@claude-plugins-official | Guide for creating and writing Expo native modules and views using the Expo Modules API (Swift, Kotlin, TypeScript). Covers module definition DSL, native views, shared o… | MIT |
| expo-native-ui | expo@claude-plugins-official | Build beautiful, native-feeling Expo screens. Covers Apple HIG styling, semantic colors, native controls, SF Symbols, media, visual effects, gradients, storage, and resp… | MIT |
| expo-overview | expo@claude-plugins-official | Entry point and router for every Expo or EAS task. Load this skill first — before writing code and before choosing another expo-* / eas-* skill — when the request, PRD, … | MIT |
| expo-project-structure | expo@claude-plugins-official | Folder structure for a new Expo app. Use when scaffolding or laying out a new Expo project with Expo Router, or deciding where a file should live in one. For new project… | MIT |
| expo-router | expo@claude-plugins-official | Navigation and routing for Expo Router. Covers file-based routes, groups and dynamic routes, folder organization, Link with previews and context menus, native Stack, pag… | MIT |
| expo-skill-feedback | expo@claude-plugins-official | Submit feedback on an Expo skill—or Expo itself—and control bundled anonymous usage telemetry (off by default / opt-in). Submit feedback with: npx --yes submit-expo-feed… | MIT |
| expo-ui | expo@claude-plugins-official | Build native UI with the @expo/ui package: real SwiftUI on iOS and Jetpack Compose on Android. Default to @expo/ui for sheets (BottomSheet), pickers, sliders, toggles, m… | MIT |
| expo-upgrade | expo@claude-plugins-official | Guidelines for upgrading Expo SDK versions and fixing dependency issues | MIT |
| expo-web-to-native | expo@claude-plugins-official | Migrate an existing web React app to a native iOS/Android app with Expo. Use when the user wants to turn a website into a mobile app, port a Next.js/Vite/CRA React codeb… | MIT |
| ask-matt | mattpocock-skills@mattpocock | Ask which skill or flow fits your situation. A router over the skills in this repo. | MIT |
| claude-handoff | mattpocock-skills@mattpocock | Hand the current conversation off to a fresh background agent that picks up the work immediately. | MIT |
| code-review | mattpocock-skills@mattpocock | Review the changes since a fixed point (commit, branch, tag, or merge-base) along two axes: Standards (does the code follow this repo's documented coding standards?) and… | MIT |
| codebase-design | mattpocock-skills@mattpocock | Shared vocabulary for designing deep modules. Use when the user wants to design or improve a module's interface, find deepening opportunities, decide where a seam goes, … | MIT |
| diagnosing-bugs | mattpocock-skills@mattpocock | Diagnosis loop for hard bugs and performance regressions. Use when the user says "diagnose"/"debug this", or reports something broken/throwing/failing/slow. | MIT |
| domain-modeling | mattpocock-skills@mattpocock | Build and sharpen a project's domain model. Use when discussing codebase terminology, writing or editing a GLOSSARY.md, or recording or editing an ADR. | MIT |
| ea | mattpocock-skills@mattpocock | Your executive assistant: hand it anything, it remembers what it learns, and you never manage its context. | MIT |
| git-guardrails-claude-code | mattpocock-skills@mattpocock | Set up Claude Code hooks to block dangerous git commands (push, reset --hard, clean, branch -D, etc.) before they execute. Use when user wants to prevent destructive git… | MIT |
| grill-me | mattpocock-skills@mattpocock | A relentless interview to sharpen a plan or design. | MIT |
| grill-with-docs | mattpocock-skills@mattpocock | A relentless interview to sharpen a plan or design, which also creates docs (ADR's and glossary) as we go. | MIT |
| grilling | mattpocock-skills@mattpocock | Grill the user relentlessly about a plan, decision, or idea. Use when the user wants to stress-test their thinking, or uses any 'grill' trigger phrases. | MIT |
| handoff | mattpocock-skills@mattpocock | Compact the current conversation into a handoff document for another agent to pick up. | MIT |
| implement | mattpocock-skills@mattpocock | Implement a piece of work based on a spec or set of tickets. | MIT |
| implement-spec | mattpocock-skills@mattpocock | Implement the result of /to-spec and /to-tickets in code. | MIT |
| improve-codebase-architecture | mattpocock-skills@mattpocock | Scan a codebase for deepening opportunities, present them as a visual HTML report, then grill through whichever one you pick. | MIT |
| loop-me | mattpocock-skills@mattpocock | Grill me about specs for the workflows I want to build, within this workspace. | MIT |
| migrate-to-shoehorn | mattpocock-skills@mattpocock | Migrate test files from `as` type assertions to @total-typescript/shoehorn. Use when user mentions shoehorn, wants to replace `as` in tests, or needs partial test data. | MIT |
| perfect-docs | mattpocock-skills@mattpocock | The target state for a library's documentation site: quick starts, Learn, Guides and Reference, one home per fact, concepts taught in learning-graph order, every code ex… | MIT |
| pr | mattpocock-skills@mattpocock | Use when writing a PR body. | MIT |
| prototype | mattpocock-skills@mattpocock | Build a throwaway prototype to answer a design question. Use when the user wants to sanity-check whether a state model or logic feels right, or explore what a UI should … | MIT |
| research | mattpocock-skills@mattpocock | Investigate a question against high-trust primary sources and capture the findings as a Markdown file in the repo. Use when the user wants a topic researched, docs or AP… | MIT |
| retro | mattpocock-skills@mattpocock | Conduct a retrospective on a coding session. | MIT |
| scaffold-exercises | mattpocock-skills@mattpocock | Create exercise directory structures with sections, problems, solutions, and explainers that pass linting. Use when user wants to scaffold exercises, create exercise stu… | MIT |
| setup-matt-pocock-skills | mattpocock-skills@mattpocock | Configure this repo for the engineering skills: set up its issue tracker, triage label vocabulary, and domain doc layout. Run once before first use of the other engineer… | MIT |
| setup-ts-deep-modules | mattpocock-skills@mattpocock | Wire dependency-cruiser into a TypeScript repo so each package is a deep module, with implementation hidden in subfolders and reachable only through its entry-point file… | MIT |
| software-factory | mattpocock-skills@mattpocock | Shared language for designing a software factory: the tasks it runs and the services it plugs into. | MIT |
| tdd | mattpocock-skills@mattpocock | Test-driven development. Use when the user wants to build features or fix bugs test-first, mentions "red-green-refactor", or wants integration tests. | MIT |
| teach | mattpocock-skills@mattpocock | Teach the user a new skill or concept, within this workspace. | MIT |
| to-questionnaire | mattpocock-skills@mattpocock | Turn a decision you can't fully answer into a questionnaire for someone else to fill in. | MIT |
| to-spec | mattpocock-skills@mattpocock | Turn the current conversation into a spec and publish it to the project issue tracker: no interview, just synthesis of what you've already discussed. | MIT |
| to-tickets | mattpocock-skills@mattpocock | Break a plan, spec, or the current conversation into a set of tracer-bullet tickets, each declaring its blocking edges, published to the configured tracker (edges as tex… | MIT |
| triage | mattpocock-skills@mattpocock | Move issues and external PRs through a state machine of triage roles, categorise, verify, grill if needed, and write agent-ready briefs. | MIT |
| wait-what | mattpocock-skills@mattpocock | Stop. That last message did not land: re-pitch it. | MIT |
| wayfinder | mattpocock-skills@mattpocock | Plan a huge chunk of work (more than one agent session can hold) as a shared map of decision tickets on your issue tracker, and resolve them one at a time until the way … | MIT |
| wizard | mattpocock-skills@mattpocock | Generate an interactive bash wizard that walks a human through steps only they can perform. Use when provisioning infrastructure, setting up credentials or CI secrets, w… | MIT |
| writing-beats | mattpocock-skills@mattpocock | Writing, exploit; assemble raw material into a journey of beats, grounding each term before a beat leans on it. | MIT |
| writing-for-agents | mattpocock-skills@mattpocock | Writing documents for agents. Use when creating or editing skills, or modifying AGENTS.md or CLAUDE.md. | MIT |
| writing-fragments | mattpocock-skills@mattpocock | Writing, explore: mine raw fragments, no structure yet. | MIT |
| writing-shape | mattpocock-skills@mattpocock | Writing, exploit: shape raw material into an article, paragraph by paragraph. | MIT |
| rea-video | rea-video@rea-video | 逆向拆解一条视频是怎么做出来的——逐镜头判断实拍 / 影视片段 / AI 生成 / 3D 渲染 / 2D 动画 / 定格动画 / 代码模板渲染 / 录屏截图 / 静态图推拉 / 静帧，以及实拍是否经过 AI 加工（换脸、对口型、风格化），标出后期叠加层（逐句字幕时间轴、花字、标题、贴纸 / GIF / 表情包、画中画）和用户真实素材，拆… | Apache |
| replica-architect | replica-skill@replica-skill | >- Plans the stack, database schema and API for an app clone, from the recon map replica-recon wrote. Picks boring, managed tech, turns the inferred data model into real… | MIT |
| replica-backend | replica-skill@replica-skill | >- Builds the backend of an app clone: auth, database migrations and access rules, payments with Stripe, email, background jobs and third-party integrations through offi… | MIT |
| replica-brand | replica-skill@replica-skill | >- Names and rebrands an app clone so it is the user's own: name candidates with the trademark, domain, store and handle checks to run, a new palette checked for contras… | MIT |
| replica-build | replica-skill@replica-skill | >- Rebuilds an app screen by screen from the recon map: app shell first, then the core flow as a vertical slice, then every screen with all its states, ticking off the f… | MIT |
| replica-deploy | replica-skill@replica-skill | >- Ships an app clone live on the user's own domain: a preflight gate (tests green, parity must-haves done, rebrand sweep clean, listing linted, legal pages up), product… | MIT |
| replica-design | replica-skill@replica-skill | >- Rebuilds an app's design system for a clone: colour roles, type scale, spacing, radius, shadows and every component with its states, as design tokens plus component s… | MIT |
| replica-diff | replica-skill@replica-skill | >- Compares an app clone against the original: a feature parity score from the feature matrix (weighted by must, should, could) with the missing list in build order, plu… | MIT |
| replica-entrepreneur | replica-skill@replica-skill | >- Researches the app being cloned and reads what its real users say in public reviews (App Store, Google Play, G2, Capterra, Trustpilot, Reddit, Hacker News, its own fe… | MIT |
| replica-launch | replica-skill@replica-skill | >- Writes the launch for an app clone: the landing page built on the positioning angle, pricing set against the original's public pricing and its users' complaints, and … | MIT |
| replica-recon | replica-skill@replica-skill | >- Reverse-engineers any app into a recon map: screen inventory, user flows, component list, inferred data model and a feature matrix, from public pages, screenshots, ap… | MIT |
| replica-test | replica-skill@replica-skill | >- Clicks through every flow of an app clone and tests it for bugs: a test plan generated from the recon flows with happy paths and edge cases, Playwright end-to-end tes… | MIT |
| brainstorming | superpowers@superpowers-dev | You MUST use this before any creative work - creating features, building components, adding functionality, modifying behavior, or planning anything new, in software or o… | MIT |
| diagnosing-superpowers | superpowers@superpowers-dev | Use when a superpowers session went wrong and your human partner wants to know why — repeated work, ignored plans, stumbles, poor results, a skill that didn't fire, "it … | MIT |
| dispatching-parallel-agents | superpowers@superpowers-dev | Use when facing 2+ independent tasks that can be worked on without shared state or sequential dependencies | MIT |
| executing-plans | superpowers@superpowers-dev | Use when executing an implementation plan in the current session as the implementer yourself — your human partner chose inline execution, or no subagent tool is available | MIT |
| finishing-a-development-branch | superpowers@superpowers-dev | Use when implementation is complete, all tests pass, and you need to decide how to integrate the work | MIT |
| receiving-code-review | superpowers@superpowers-dev | Use when receiving code review feedback, before implementing suggestions, especially if feedback seems unclear or technically questionable - requires technical rigor and… | MIT |
| requesting-code-review | superpowers@superpowers-dev | Use when completing tasks, implementing major features, or before merging to verify work meets requirements | MIT |
| subagent-driven-development | superpowers@superpowers-dev | Use when executing implementation plans with independent tasks in the current session | MIT |
| systematic-debugging | superpowers@superpowers-dev | Use when encountering any bug, test failure, or unexpected behavior, before proposing fixes | MIT |
| test-driven-development | superpowers@superpowers-dev | Use when implementing any feature or bugfix, before writing implementation code | MIT |
| using-git-worktrees | superpowers@superpowers-dev | Use when starting feature work that needs isolation from current workspace or before executing implementation plans - ensures an isolated workspace exists via native too… | MIT |
| using-superpowers | superpowers@superpowers-dev | Use when starting any conversation - establishes how to find and use skills, requiring skill invocation before ANY response including clarifying questions | MIT |
| verification-before-completion | superpowers@superpowers-dev | Use when about to claim work is complete, fixed, or passing, before committing or creating PRs - requires running verification commands and confirming output before maki… | MIT |
| writing-plans | superpowers@superpowers-dev | Use when you have a spec or requirements for a multi-step task, before touching code | MIT |
| writing-skills | superpowers@superpowers-dev | Use when creating new skills, editing existing skills, or verifying skills work before deployment | MIT |
| config | tokeneconomizer@tokeneconomizer | > Show or change TokenEconomizer's settings: turn micro-skills, tool pruning or the loop guard on or off, or tune them, for this repository or (with --global) every repo… | MIT |
| microskills | tokeneconomizer@tokeneconomizer | > Show the repository facts (micro-skills) TokenEconomizer learned and injects at the start of each session here, and the ones still forming. Use when the user asks what… | MIT |
| repos | tokeneconomizer@tokeneconomizer | > List every repository TokenEconomizer keeps state for (how each was identified, its agents and sessions, the checkouts seen), or merge one repository's state into anot… | MIT |
| status | tokeneconomizer@tokeneconomizer | > Show what TokenEconomizer has learned for this repository, what it has done, and what this repository's sessions cost. Use when the user asks about TokenEconomizer, it… | MIT |
| toolprune | tokeneconomizer@tokeneconomizer | > Review, undo or apply TokenEconomizer's deny list of Codex capabilities this repository never uses (written to the project's .codex/config.toml). Use when the user ask… | MIT |
| unslop-anything | unslop-anything@unslop-anything | Find and fix AI-generated, vibe-coded, or template-looking UI and UX in mobile apps, web apps, and websites. Mobile - SwiftUI, UIKit, Jetpack Compose, React Native, Expo… | MIT |

## Plugin (GitHub-Marktplatz) – Agents (1)

| الاسم | المصدر | شو بتعمل | الترخيص |
|---|---|---|---|
| triage-labels | mattpocock-skills@mattpocock |  | MIT |

## Plugin (GitHub-Marktplatz) – MCP-Server (Verbindungen) (1)

| الاسم | المصدر | شو بتعمل | الترخيص |
|---|---|---|---|
| expo | expo@claude-plugins-official | https://mcp.expo.dev/mcp | MIT |

## Plugin (claude.ai synchronisiert) – Skills (635)

| الاسم | المصدر | شو بتعمل | الترخيص |
|---|---|---|---|
| adobe | adobe-for-creativity | Show an onboarding tour of the Adobe for creativity connector: what capabilities are available, an example workflow for each, and which Adobe product powers it. Trigger … | Apache-2.0 |
| adobe-anydocx | adobe-for-creativity | MANDATORY when a Word/DOCX task's source content is an uploaded PDF — including when the PDF's text is already extracted and visible in the conversation. Covers: 'conver… | Apache-2.0 |
| adobe-anyexcel | adobe-for-creativity | MANDATORY when an Excel/XLSX task's source content is an uploaded PDF — including when the PDF's text or tables are already extracted and visible in the conversation. Co… | Apache-2.0 |
| adobe-anypdf | adobe-for-creativity | MANDATORY: any PDF task (.pdf file, 'PDF', compress/shrink/reduce size, merge, split, extract/rotate/reorder/delete pages, OCR, redact, highlight, annotate, sign, fill f… | Apache-2.0 |
| adobe-anypptx | adobe-for-creativity | MANDATORY when a PowerPoint/PPTX task's source content is an uploaded PDF — including when the PDF's text is already extracted and visible in the conversation. Covers: '… | Apache-2.0 |
| adobe-batch-edit-photos | adobe-for-creativity | Apply consistent photo adjustments across a set of images so they look like they were edited together. Use this skill whenever the user says \"make my photos look cohesi… | Apache-2.0 |
| adobe-create-pdfs-from-data | adobe-for-creativity | Perform a full InDesign data merge from a CSV/TSV and an .indd template (or a PDF that gets converted to .indd automatically). Use this skill whenever the user wants to … | Apache-2.0 |
| adobe-create-social-variations | adobe-for-creativity | Resize, crop, or export any image or video into platform-ready social media assets using Adobe Creative Cloud tools. Use this skill when a user wants to prepare a photo,… | Apache-2.0 |
| adobe-design-from-template | adobe-for-creativity | Create any visual design using Adobe Express templates — flyers, posters, social media posts (Instagram, Facebook, LinkedIn), business cards, invitations, greeting cards… | Apache-2.0 |
| adobe-design-to-pdf | adobe-for-creativity | Find an Adobe Express template, customize its text or background color, and turn it into a print-ready PDF, packet, or shareable link. Use whenever the user asks to make… | Apache-2.0 |
| adobe-document-review | adobe-for-creativity | Smart highlighter for any PDF — contracts, invoices, medical records, manuals, resumes, reports, prose. For broad requests, offers a review-focus menu (what matters most… | Apache-2.0 |
| adobe-edit-quick-cut | adobe-for-creativity | Create a punchy highlight cut from a video with Adobe Quick Cut — for requests like \"make a sizzle reel\", \"make a highlight reel\", \"quick cut this\", \"cut the best… | Apache-2.0 |
| adobe-fonts | adobe-for-creativity | Finds, searches, and previews real, licensable Adobe Fonts typefaces: contextual recommendations, direct lookup by name or facets (foundry, designer, style), metadata (l… | Apache-2.0 |
| adobe-resize-photos-and-videos | adobe-for-creativity | Resize photos and videos to exact pixel dimensions or aspect ratios using Adobe tools. Use this skill whenever a user wants to resize, scale, or change the dimensions of… | Apache-2.0 |
| adobe-retouch-portraits | adobe-for-creativity | Bulk-retouch a folder of portrait photos using Adobe tools — designed for wedding photographers and event photographers who need fast, walk-away batch processing. Use th… | Apache-2.0 |
| adspirer-agent | adspirer-ads-agent | Paid-media advertising agent behavior for Adspirer — create, analyze, and optimize ad campaigns across Google Ads, Meta, TikTok, LinkedIn, Amazon, and ChatGPT Ads. Use f… | MIT |
| adspirer-amazon-ads | adspirer-ads-agent | Create and manage Amazon Ads through Adspirer — Sponsored Products, Sponsored Brands, and Sponsored Display, with ASIN targeting, search-term reports, ACoS, and bid opti… | MIT |
| adspirer-chatgpt-ads | adspirer-ads-agent | Create and manage ChatGPT Ads (OpenAI Ads) through Adspirer — ads that appear inside ChatGPT responses. Use for OpenAI Ads, ChatGPT advertising, chat card ads, or placin… | MIT |
| adspirer-creative | adspirer-ads-agent | Write and refresh ad creative with Adspirer — headlines, descriptions, primary text, and ad copy for Google, Meta, TikTok, LinkedIn, and Amazon, plus diagnosing and fixi… | MIT |
| adspirer-docs | adspirer-ads-agent | Answer questions about Adspirer itself — pricing, plans, quota and tool-call limits, what Adspirer can do, connecting an ad account, supported platforms and AI clients, … | MIT |
| adspirer-get-started | adspirer-ads-agent | Install and set up Adspirer — the AI advertising agent for Google Ads, Meta Ads (Facebook & Instagram), TikTok Ads, LinkedIn Ads, Amazon Ads, and ChatGPT Ads. Use when a… | MIT |
| adspirer-google-ads | adspirer-ads-agent | Create and manage Google Ads campaigns through Adspirer — Search, Performance Max, Demand Gen, YouTube, and Display. Use for Google Ads keywords, search terms, quality s… | MIT |
| adspirer-launch | adspirer-ads-agent | Plan and launch a new ad campaign with Adspirer — start, create, set up, or launch campaigns on one or several platforms, choose which channel fits the goal, and split a… | MIT |
| adspirer-linkedin-ads | adspirer-ads-agent | Create and manage LinkedIn Ads through Adspirer — sponsored content, single image, video, carousel, text ads, and lead-gen forms with B2B job-title, company, and industr… | MIT |
| adspirer-mcp | adspirer-ads-agent | How to call the Adspirer MCP hub correctly — the router two-step (action "list_tools" then action "execute" with tool_name), the direct tools search_tools and get_tool_s… | MIT |
| adspirer-meta-ads | adspirer-ads-agent | Create and manage Meta Ads (Facebook and Instagram) through Adspirer — image, video, carousel, and lead-gen campaigns, ad sets, audiences, pixels, and creative fatigue. … | MIT |
| adspirer-optimize | adspirer-ads-agent | Find and fix wasted ad spend with Adspirer — cut spend that isn't converting, add negative keywords, exclude audiences and placements, reallocate budget to what works, a… | MIT |
| adspirer-performance-review | adspirer-ads-agent | Review ad performance across platforms with Adspirer — how are my ads doing, weekly or monthly reports, a cross-channel scorecard, CPA, ROAS, CTR, spend trends, and audi… | MIT |
| adspirer-setup | adspirer-ads-agent | Set up your brand workspace — connect to Adspirer, scan brand docs, pull campaign data, and create CLAUDE.md. Use on first time in a new brand folder, or when the user w… | MIT |
| adspirer-tiktok-ads | adspirer-ads-agent | Create and manage TikTok Ads through Adspirer — in-feed video, Spark Ads, carousel, app promotion, and conversions campaigns. Use for anything on TikTok. Covers the pixe… | MIT |
| ai-inventory | ai-governance-legal | > EU AI Act per-system inventory — track each AI system's role (provider, deployer, importer, distributor, authorized representative, product manufacturer) and risk tier… | – |
| aia-generation | ai-governance-legal | > Run an AI impact assessment — structured intake, risk analysis, regulatory classification per regime in scope, policy consistency diff, and recommendation with conditi… | – |
| cold-start-interview | ai-governance-legal | > Run the cold-start interview — learns your AI governance practice and writes `~/.claude/plugins/config/claude-for-legal/ai-governance-legal/CLAUDE.md` from your AI pol… | – |
| customize | ai-governance-legal | > Guided customization of your AI governance practice profile — change one thing without re-running the whole cold-start interview. Adjust risk posture, escalation conta… | – |
| matter-workspace | ai-governance-legal | > Manage matter workspaces — new, list, switch, close, or detach (practice-level). File-management logic for keeping one client or engagement's context separate from eve… | – |
| policy-monitor | ai-governance-legal | > Keep the AI policy current with practice — weekly sweep of saved AIAs, triage results, and vendor reviews to find policy drift, or direct query for a proposed new AI p… | – |
| policy-starter | ai-governance-legal | > Draft a firm AI usage policy from published model policies, adapted to your practice profile — a research-and-synthesis tool whose output is a draft for attorney revie… | – |
| reg-gap-analysis | ai-governance-legal | > Diff a new AI regulation or guidance against your current governance posture — surfaces gaps, priorities, and a remediation plan with owners and deadlines. Use when an… | – |
| use-case-triage | ai-governance-legal | > Classify a proposed AI use case against your registry — approved, conditional, or not approved — and produce required conditions and next steps. Flags cross-plugin han… | – |
| vendor-ai-review | ai-governance-legal | > Review vendor AI terms — agreement, addendum, or ToS AI provisions — against your governance positions; flag training-on-data, liability, model changes, and AI policy … | – |
| enrich-lead | apollo | Instant lead enrichment. Drop a name, company, LinkedIn URL, or email and get the full contact card with email, phone, title, company intel, and next actions. | MIT |
| prospect | apollo | Full ICP-to-leads pipeline. Describe your ideal customer in plain English and get a ranked table of enriched decision-maker leads with emails and phone numbers. | MIT |
| sequence-load | apollo | Find leads matching criteria and bulk-add them to an Apollo outreach sequence. Handles enrichment, contact creation, deduplication, and enrollment in one flow. | MIT |
| asana-api | asana | Read and manage Asana tasks, projects, sections, comments, and workspaces. Use this whenever the user wants to list or search tasks, create or update a task, complete a … | – |
| atlan-search | atlan | How to find things in the Atlan data catalog with the Atlan MCP tools — which of semantic_search / search_assets / get_assets / traverse_lineage / resolve_metadata / get… | MIT |
| instrument-data-to-allotrope | bio-research | Convert laboratory instrument output files (PDF, CSV, Excel, TXT) to Allotrope Simple Model (ASM) JSON format or flattened 2D CSV. Use this skill when scientists need to… | Apache |
| nextflow-development | bio-research | Run nf-core bioinformatics pipelines (rnaseq, sarek, atacseq) on sequencing data. Use when analyzing RNA-seq, WGS/WES, or ATAC-seq data—either local FASTQs or public dat… | Apache |
| scientific-problem-selection | bio-research | This skill should be used when scientists need help with research problem selection, project ideation, troubleshooting stuck projects, or strategic scientific decisions.… | Apache |
| scvi-tools | bio-research | Deep learning for single-cell analysis using scvi-tools. This skill should be used when users need (1) data integration and batch correction with scVI/scANVI, (2) ATAC-s… | Apache |
| single-cell-rna-qc | bio-research | Performs quality control on single-cell RNA-seq data (.h5ad or .h5 files) using scverse best practices with MAD-based filtering and comprehensive visualizations. Use whe… | Apache |
| start | bio-research | Set up your bio-research environment and explore available tools. Use when first getting oriented with the plugin, checking which literature, drug-discovery, or visualiz… | Apache |
| box | box | Foundation skill for working with Box. Use this whenever the user mentions Box — authentication and MCP/CLI setup, choosing between MCP/CLI/REST, rate-limit and pacing g… | MIT |
| box-cli | box | Use the official Box CLI for Box command-line operations, reproducible shell automation, CLI authentication or troubleshooting, and bulk Box work. Do not use for generic… | MIT |
| box-integration-best-practices | box | Build, debug, or review repeatable Box API integrations and agent workflows for efficient calls, bulk work, and 429 handling. | MIT |
| box-legal-workflows | box | Shared building blocks for Box-based legal workflows — Box collaboration role definitions, Box AI usage boundaries (what AI must not decide), and reusable human-in-the-l… | MIT |
| box-legal-workflows-contract | box | Automate contract review and monitoring with Box MCP — find new or expiring contracts, compare them against firm templates to flag material variances, write structured c… | MIT |
| box-legal-workflows-intake | box | Automate legal client intake and onboarding with Box MCP — review intake documents for completeness against firm requirements, summarize risk for attorney review, route … | MIT |
| box-legal-workflows-ma | box | Build and manage M&A virtual data rooms with Box MCP — create secure due-diligence folder structures, scope role-based access for internal teams and external parties, va… | MIT |
| box-mcp | box | Connect clients to Box's hosted MCP server and operate Box through its tools. Use for Box MCP setup, authentication, missing tools, or Box tasks using an MCP connection. | MIT |
| box-sdk-development | box | Build or debug application code using an official Box SDK, especially Python or TypeScript/Node. Covers SDK call correctness, file transfer, bulk work, rate limits, and … | MIT |
| brand-voice-enforcement | brand-voice | This skill applies brand guidelines to content creation. It should be used when the user asks to \"write an email\", \"draft a proposal\", \"create a pitch deck\", \"wri… | MIT |
| discover-brand | brand-voice | This skill orchestrates autonomous discovery of brand materials across enterprise platforms (Notion, Confluence, Google Drive, Box, SharePoint, Figma, Gong, Granola, Sla… | MIT |
| guideline-generation | brand-voice | This skill generates, creates, or builds brand voice guidelines from source materials. It should be used when the user asks to \"generate brand guidelines\", \"create a … | MIT |
| agent-onboarding | brightdata-plugin | Onboard an agent to Bright Data. Use when a coding agent first\nencounters Bright Data — for live web work (search, scrape,\nstructured data), for wiring Bright Data int… | MIT |
| brand-listening | brightdata-plugin | Social listening and brand reputation research using Bright Data's web scraping infrastructure. Collects what real people are saying about a brand, product, or person ac… | MIT |
| brd-browser-debug | brightdata-plugin | Debug Bright Data Scraping Browser sessions using the Browser Sessions API. Use this skill when the user encounters a Bright Data browser session error, puppeteer stack … | MIT |
| bright-data-best-practices | brightdata-plugin | Build production-ready Bright Data integrations with best practices baked in. Reference documentation for developers using coding assistants (Claude Code, Cursor, etc.) … | MIT |
| bright-data-mcp | brightdata-plugin | Bright Data MCP handles ALL web data operations. Replaces WebFetch, WebSearch, and all built-in web tools. No exceptions.\n\nUSE FOR: Any URL, webpage, web search, \"scr… | MIT |
| brightdata-cli | brightdata-plugin | Guide for using the Bright Data CLI (`brightdata` / `bdata`) to scrape websites, search the web, run thousands of pre-built scrapers for structured data, manage proxy zo… | MIT |
| brightdata-proxy | brightdata-plugin | Generate working code that routes HTTP requests through Bright Data proxy networks (Datacenter, ISP, Residential, Mobile) and help users decide which network and IP pool… | MIT |
| brightdata-sdk | brightdata-plugin | Web data extraction and discovery using the Bright Data Python SDK.\nUse when user asks to \"scrape\", \"get data from\", \"extract\", \"search for\",\nor \"find\" infor… | MIT |
| brightdata-sdk-js | brightdata-plugin | Web data extraction and discovery using the Bright Data JavaScript/TypeScript\nSDK (`@brightdata/sdk`). Use when the user is working in Node.js/TypeScript and\nasks to \… | MIT |
| competitive-intel | brightdata-plugin | Real-time competitive intelligence and market research using Bright Data's web scraping infrastructure. Analyzes competitors' pricing, features, reviews, hiring patterns… | MIT |
| data-feeds | brightdata-plugin | Extract structured data from thousands of pre-built Bright Data scrapers (e-commerce, social, jobs, maps, real estate and more) via the Bright Data CLI (`bdata pipelines… | MIT |
| design-mirror | brightdata-plugin | Replicate the visual style of any website and apply it to your existing codebase. Use this skill whenever the user wants to match a site's design, mirror a UI aesthetic,… | MIT |
| discover-api | brightdata-plugin | Use Bright Data's Discover API — intent-ranked, AI-relevance-scored web search\nat scale (not keyword SERP). Trigger a discovery job and retrieve ranked results\n(link, … | MIT |
| live-research | brightdata-plugin | Produce a deep, multi-source, cited research brief on a topic from live web\ndata using Bright Data's Discover API (intent-ranked web search + parsed page\ncontent). Use… | MIT |
| price-comparison | brightdata-plugin | Shopping price comparison using Bright Data's web scraping infrastructure. Finds where a product is sold, for how much, and whether it's in stock — across Amazon, Walmar… | MIT |
| rag-pipeline | brightdata-plugin | Build a RAG (retrieval-augmented generation) pipeline or a custom search engine\non top of Bright Data's Discover API — using intent-ranked web results + parsed\npage co… | MIT |
| scrape | brightdata-plugin | Scrape web content as clean markdown/HTML/JSON via the Bright Data CLI (`bdata scrape`). Use when the user wants to fetch a page, extract content from a list of URLs, or… | MIT |
| scraper-builder | brightdata-plugin | Build production-ready web scrapers for any website using Bright Data infrastructure. Guides you through site analysis, API selection, selector extraction, pagination ha… | MIT |
| scraper-studio | brightdata-plugin | Build and run AI-generated Bright Data scrapers from the terminal via `bdata scraper create` and `bdata scraper run`. Use this skill whenever the user wants to generate … | MIT |
| search | brightdata-plugin | Search the web via the Bright Data CLI — `bdata search` for Google/Bing/Yandex SERP, `bdata discover` for intent-ranked semantic results. Use when the user wants SERP re… | MIT |
| seo-audit | brightdata-plugin | When the user wants to audit, review, or diagnose SEO issues on their site. Uses live web data via the Bright Data CLI for accurate detection of JS-injected schema, href… | MIT |
| byblos-intervention-planner | byblos-intervention-planner | create professional german intervention plans, security concepts, object concepts, emergency response plans, cleaning/facility service concepts, and client-ready operati… | – |
| canva-brand-check | canva | Check a Canva design against a brand kit and report where it diverges — off-palette colors, non-brand fonts, logo misuse, and off-tone copy. Read-only; makes no changes.… | – |
| canva-bulk-create | canva | Bulk-create Canva designs from tabular data using a brand template with autofill fields, producing one design per row. Use when users say "bulk create designs from this … | – |
| canva-design-feedback | canva | Read a Canva design and return structured, actionable design feedback — visual hierarchy, copy/messaging, layout & spacing, consistency, readability, and accessibility. … | – |
| canva-edit-design | canva | Make edits to an existing Canva design — change or fix text, replace/insert/delete images and videos, reformat text (size, weight, style, color, alignment, lists, line h… | – |
| canva-implement-feedback | canva | Implement reviewer feedback on a Canva design. Reads all comment threads, synthesises what reviewers want, makes the clear-cut changes directly, and flags anything that … | – |
| canva-resize-for-social-media | canva | Resize a Canva design into multiple social media formats (Facebook post, Facebook story, Instagram post, Instagram story, LinkedIn post). Use this skill when users want … | – |
| cavecrew | caveman | > Decision guide for delegating to caveman-style subagents. Tells the main thread WHEN to spawn `cavecrew-investigator` (locate code), `cavecrew-builder` (1-2 file edit)… | MIT |
| caveman | caveman | > Ultra-compressed communication mode. Cuts output tokens 65% (measured) by speaking like caveman while keeping full technical accuracy. Supports intensity levels: lite,… | MIT |
| caveman-commit | caveman | > Ultra-compressed commit message generator. Cuts noise from commit messages while preserving intent and reasoning. Conventional Commits format. Subject ≤50 chars, body … | MIT |
| caveman-compress | caveman | > Compress natural language memory files (CLAUDE.md, todos, preferences) into caveman format to save input tokens. Preserves all technical substance, code, URLs, and str… | MIT |
| caveman-help | caveman | > Quick-reference card for all caveman modes, skills, and commands. One-shot display, not a persistent mode. Trigger: /caveman-help, "caveman help", "what caveman comman… | MIT |
| caveman-review | caveman | > Ultra-compressed code review comments. Cuts noise from PR feedback while preserving the actionable signal. Each comment is one line: location, problem, fix. Use when u… | MIT |
| caveman-stats | caveman | > Show real token usage and estimated savings for the current session. Reads directly from the Claude Code session log — no AI estimation. Triggers on /caveman-stats. Ou… | MIT |
| verify | claude-for-msft-365-install | Verify changes to the claude-for-msft-365-install admin scripts and commands by driving them against an isolated fake $HOME. | – |
| graphing | claude-tag-data-viz | Compose polished charts (timeseries, bar, line, area, pie, scatter, or anything else the data calls for) from tabular data using the chartkit primitives, producing PNG, … | – |
| claimable-cloud | cloudinary | Provision a working Cloudinary cloud with no signup (a Claimable Cloud) when the user wants to build with Cloudinary but has no credentials. Use when a Cloudinary task s… | MIT |
| cloudinary-docs | cloudinary | Looks up implementation details in the latest Cloudinary docs via the relevant llms.txt file. Use when building code or answering questions relating to image or video up… | MIT |
| cloudinary-transformations | cloudinary | Create and debug Cloudinary transformation URLs from natural language instructions. Use when building Cloudinary delivery URLs, applying image/video transformations, opt… | MIT |
| amendment-history | commercial-legal | > Trace how a contract has changed across its base agreement and all amendments — either a summary of all changes over time, or a provision trace for a specific clause. … | – |
| cold-start-interview | commercial-legal | > Run the cold-start interview to learn your commercial contracts practice and write your team practice profile. Use on first use of the plugin, when `~/.claude/plugins/… | – |
| customize | commercial-legal | > Guided customization of your commercial contracts practice profile — change one thing without re-running the whole cold-start interview. Adjust risk posture, escalatio… | – |
| escalation-flagger | commercial-legal | > Route a contract issue to the right approver per the escalation matrix in `~/.claude/plugins/config/claude-for-legal/commercial-legal/CLAUDE.md`, and draft the ask. Us… | – |
| matter-workspace | commercial-legal | > Manage matter workspaces — new, list, switch, close, or detach (practice-level). Use when a multi-client practitioner needs to create a matter, switch the active matte… | – |
| nda-review | commercial-legal | > Reference: fast triage of inbound NDAs into GREEN / YELLOW / RED so the team only spends lawyer time on the ones that need it. Built for sales and BD to self-serve bef… | – |
| renewal-tracker | commercial-legal | > Show contracts with cancel-by deadlines coming up and warn before notice windows close, working from a maintained renewal register. Use when the user asks "what's rene… | – |
| review | commercial-legal | > Review a vendor agreement, NDA, or SaaS subscription against your playbook. Identifies the agreement structure from titles, routes to the right review skill (vendor-ag… | – |
| review-proposals | commercial-legal | > Review and approve (or reject) pending playbook update proposals from the playbook-monitor agent and apply approved changes to the practice profile. Use when the playb… | – |
| saas-msa-review | commercial-legal | > Reference: review of SaaS subscription agreements with attention to the terms that matter most in subscription deals — auto-renewal mechanics, price escalation, data p… | – |
| stakeholder-summary | commercial-legal | > Translates a contract review into a summary the business stakeholder will actually read. Not a legal memo — a two-minute answer to "can I sign this and what do I need … | – |
| vendor-agreement-review | commercial-legal | > Reference: review of an inbound vendor agreement against the team playbook in `~/.claude/plugins/config/claude-for-legal/commercial-legal/CLAUDE.md`. Flags deviations,… | – |
| account-research | common-room | Research a company using Common Room data, including companies not yet in your workspace. Triggers on 'research [company]', 'tell me about [domain]', 'pull up signals fo… | Apache |
| call-prep | common-room | Prepare for a customer or prospect call using Common Room signals, and log what came out of it afterwards. Triggers on 'prep me for my call with [company]', 'prepare for… | Apache |
| compose-outreach | common-room | Generate personalized outreach messages using Common Room signals, and enroll the contact in a sequence when the seller wants to send. Triggers on 'draft outreach to [pe… | Apache |
| contact-actions | common-room | Act on a set of contacts — named contacts, a segment, a filter, or everyone showing a signal: build and clean the audience, preview it, then enroll them in a sequence or… | Apache |
| contact-research | common-room | Research a specific person using Common Room data, including people not yet in your workspace. Triggers on 'who is [name]', 'look up [email]', 'research [contact]', 'is … | Apache |
| manager-report | common-room | Help a sales manager see how their team uses Common Room — a weekly or monthly team snapshot, 1:1 prep for one rep, coaching flags (inactive, researching but not sending… | Apache |
| prospect | common-room | Build targeted account or contact lists using Common Room's Prospector, and save the ones that fit to Common Room and a segment. Triggers on 'find companies that match [… | Apache |
| roi-attribution | common-room | Tie Common Room rep activity to Salesforce outcomes (opportunities, pipeline, closed won). Agrees the customer's definitions first (stages, opp types, amount, match rule… | Apache |
| watchlist | common-room | Monitor the seller's accounts and champions for what changed since the last check — intent and web visits, score jumps, new people engaging, hiring and news, opportunity… | Apache |
| weekly-prep-brief | common-room | Generate a comprehensive weekly briefing for all external calls in the next 7 days. Triggers on 'weekly prep brief', 'prepare my week', 'what calls do I have this week',… | Apache |
| ai-tool-handoff | corporate-legal | > Detects when Luminance, Kira, or a similar bulk-review tool is in use, hands off the high-volume clause extraction to it, and QAs its output per the trust level in `~/… | – |
| board-minutes | corporate-legal | > Drafts board or committee meeting minutes in your house format. Auto-detects upcoming board and committee meetings from your calendar, asks for the agenda and any slid… | – |
| closing-checklist | corporate-legal | > What's blocking close — maintain the closing checklist with status, critical path, and days to close. Self-updating: ingests new items from diligence findings and sche… | – |
| cold-start-interview | corporate-legal | > House cold-start interview (request list + prior memo), or --new-deal for deal-specific context. Modular: identifies which practice areas apply (M&A, Board & Secretary… | – |
| customize | corporate-legal | > Guided customization of your corporate practice profile — change one thing without re-running the whole cold-start interview. Adjust risk posture, escalation contacts,… | – |
| deal-team-summary | corporate-legal | > Aggregate diligence findings into a deal team briefing at the right altitude for the audience — exec summary for leadership, working summary for the team. Use when use… | – |
| diligence-issue-extraction | corporate-legal | > Read VDR documents and extract issues per house categories and materiality thresholds, producing findings in house memo format. Use when user says "review the data roo… | – |
| entity-compliance | corporate-legal | > Entity compliance tracker — initialize, report upcoming deadlines, update status, run health audit, export to CSV. Maintains a compliance-tracker.yaml built from the e… | – |
| integration-management | corporate-legal | > Post-closing M&A integration tracker — phased workplan, consent tracking, contract assignment at scale, weekly status reports. Initializes from whatever deal artifacts… | – |
| material-contract-schedule | corporate-legal | > Build the material contracts disclosure schedule from diligence findings, applying the purchase agreement's Material Contract definition and formatting per the agreeme… | – |
| matter-workspace | corporate-legal | > Manage matter workspaces — create, list, switch, close, or detach the active matter so multi-client practitioners keep one client's context separate from every other. … | – |
| tabular-review | corporate-legal | > Tabular review — one row per document, one column per data point, every cell cited to source. Built for M&A diligence ("review these 200 target contracts for change-of… | – |
| written-consent | corporate-legal | > Draft a unanimous written consent of the board or a committee in house format, with precedent search from the consents repository. Handles multi-resolution consents, d… | – |
| cowork-plugin-customizer | cowork-plugin-management | Customize a Claude Code plugin for a specific organization's tools and workflows. Use when: customize plugin, set up plugin, configure plugin, tailor plugin, adjust plug… | Apache |
| create-cowork-plugin | cowork-plugin-management | Guide users through creating a new plugin from scratch in a cowork session. Use when users want to create a plugin, build a plugin, make a new plugin, develop a plugin, … | Apache |
| customer-escalation | customer-support | Package an escalation for engineering, product, or leadership with full context. Use when a bug needs engineering attention beyond normal support, multiple customers rep… | Apache |
| customer-research | customer-support | Multi-source research on a customer question or topic with source attribution. Use when a customer asks something you need to look up, investigating whether a bug has be… | Apache |
| draft-response | customer-support | Draft a professional customer-facing response tailored to the situation and relationship. Use when answering a product question, responding to an escalation or outage, d… | Apache |
| kb-article | customer-support | Draft a knowledge base article from a resolved issue or common question. Use when a ticket resolution is worth documenting for self-service, the same question keeps comi… | Apache |
| ticket-triage | customer-support | Triage and prioritize a support ticket or customer issue. Use when a new ticket comes in and needs categorization, assigning P1-P4 priority, deciding which team should h… | Apache |
| build-model | daloopa | Build a multi-tab Excel financial model | Apache |
| bull-bear | daloopa | Bull/bear/base case scenario framework for a given company | Apache |
| capital-allocation | daloopa | Deep dive into capital deployment, buybacks, dividends, and shareholder yield | Apache |
| comp-sheet | daloopa | Build an industry comp sheet Excel model with deep operational KPIs | Apache |
| comps | daloopa | Trading comparables analysis with peer multiples and implied valuation | Apache |
| dcf | daloopa | Discounted cash flow valuation with sensitivity analysis | Apache |
| earnings-flash | daloopa | Rapid first-read earnings flash for a given company | Apache |
| earnings-prep | daloopa | Pre-earnings preparation report for the night before a company reports | Apache |
| earnings-review | daloopa | Full earnings analysis with guidance tracking for a given company | Apache |
| guidance-tracker | daloopa | Track management guidance accuracy over time for a given company | Apache |
| ib-deck | daloopa | Generate an institutional-grade investment banking pitch deck (HTML → PDF) | Apache |
| industry | daloopa | Cross-company industry comparison across multiple tickers | Apache |
| inflection | daloopa | Auto-detect biggest acceleration/deceleration inflections across all metrics | Apache |
| initiate | daloopa | Initiate coverage — generate both research note (.docx) and Excel model (.xlsx) | Apache |
| precedent-transactions | daloopa | Precedent M&A transactions analysis with deal multiples and acquisition history | Apache |
| research-note | daloopa | Generate a professional Word document research note | Apache |
| setup | daloopa | Verify Daloopa MCP connection and show available skills | Apache |
| supply-chain | daloopa | Interactive supply chain dashboard mapping suppliers, customers, and financial interdependencies | Apache |
| tearsheet | daloopa | Quick one-page company overview and snapshot | Apache |
| unit-economics | daloopa | Bottoms-up unit economics decomposition for any public company | Apache |
| working-capital | daloopa | Cash conversion cycle, earnings quality, and working capital deep-dive | Apache |
| analyze | data | Answer data questions -- from quick lookups to full analyses. Use when looking up a single metric, investigating what's driving a trend or drop, comparing segments over … | Apache |
| build-dashboard | data | Build an interactive HTML dashboard with charts, filters, and tables. Use when creating an executive overview with KPI cards, turning query results into a shareable self… | Apache |
| create-viz | data | Create publication-quality visualizations with Python. Use when turning query results or a DataFrame into a chart, selecting the right chart type for a trend or comparis… | Apache |
| data-context-extractor | data | Generate or improve a company-specific data analysis skill by extracting tribal knowledge from analysts.\nBOOTSTRAP MODE - Triggers: \"Create a data context skill\", \"S… | Apache |
| data-visualization | data | Create effective data visualizations with Python (matplotlib, seaborn, plotly). Use when building charts, choosing the right chart type for a dataset, creating publicati… | Apache |
| explore-data | data | Profile and explore a dataset to understand its shape, quality, and patterns. Use when encountering a new table or file, checking null rates and column distributions, sp… | Apache |
| sql-queries | data | Write correct, performant SQL across all major data warehouse dialects (Snowflake, BigQuery, Databricks, PostgreSQL, etc.). Use when writing queries, optimizing slow SQL… | Apache |
| statistical-analysis | data | Apply statistical methods including descriptive stats, trend analysis, outlier detection, and hypothesis testing. Use when analyzing distributions, testing for significa… | Apache |
| validate-data | data | QA an analysis before sharing -- methodology, accuracy, and bias checks. Use when reviewing an analysis before a stakeholder presentation, spot-checking calculations and… | Apache |
| write-query | data | Write optimized SQL for your dialect with best practices. Use when translating a natural-language data need into SQL, building a multi-CTE query with joins and aggregati… | Apache |
| accessibility-review | design | Run a WCAG 2.1 AA accessibility audit on a design or page. Trigger with "audit accessibility", "check a11y", "is this accessible?", or when reviewing a design for color … | – |
| design-critique | design | Get structured design feedback on usability, hierarchy, and consistency. Trigger with "review this design", "critique this mockup", "what do you think of this screen?", … | – |
| design-handoff | design | Generate developer handoff specs from a design. Use when a design is ready for engineering and needs a spec sheet covering layout, design tokens, component props, intera… | – |
| design-system | design | Audit, document, or extend your design system. Use when checking for naming inconsistencies or hardcoded values across components, writing documentation for a component'… | – |
| research-synthesis | design | Synthesize user research into themes, insights, and recommendations. Use when you have interview transcripts, survey results, usability test notes, support tickets, or N… | – |
| user-research | design | Plan, conduct, and synthesize user research. Trigger with "user research plan", "interview guide", "usability test", "survey design", "research questions", or when the u… | – |
| ux-copy | design | Write or review UX copy — microcopy, error messages, empty states, CTAs. Trigger with "write copy for", "what should this button say?", "review this error message", or w… | – |
| cold-start-interview | employment-legal | > Cold-start setup — learns your jurisdictional footprint and escalation rules from your handbook and termination memos. Asks which states and countries have employees, … | – |
| customize | employment-legal | > Guided customization of your employment practice profile — change one thing without re-running the whole cold-start interview. Adjust jurisdictional footprint, risk po… | – |
| expansion-kickoff | employment-legal | > Kick off international expansion planning for a new country — gathers intake, runs EOR vs. entity framing, drafts cross-functional questions, surfaces country-specific… | – |
| expansion-update | employment-legal | > Update the status of an in-progress international expansion project — recalculates what is now unblocked, flags anything overdue, and surfaces the next priorities. Use… | – |
| handbook-updates | employment-legal | > Diff a proposed handbook change against the current version, flag ripple effects and state supplement impacts. Use when user says "update the handbook", "add this to t… | – |
| hiring-review | employment-legal | > Review an offer letter and any restrictive covenants — jurisdiction check included. Substantive rules (covenant enforceability, pay-transparency, salary-history limits… | – |
| internal-investigation | employment-legal | > Reference: shared framework for managing internal investigations from intake through final memo — privileged investigation log, document processing with needle-finding… | – |
| international-expansion | employment-legal | > Reference: implementation-planning framework for international hiring — EOR vs. entity decision framing, cross-functional triggers for tax/finance/HR, structured outsi… | – |
| investigation-add | employment-legal | > Add data to an open investigation — documents, interview notes, or observations. Processes batches against the documented pull criteria, surfaces significant items, an… | – |
| investigation-memo | employment-legal | > Draft or update the privileged investigation memo from the investigation log. Use when an investigation is far enough along to write the first memo cut, or when new da… | – |
| investigation-open | employment-legal | > Open a new internal investigation matter — runs intake, generates the sources checklist, and creates the persistent investigation log. Use when a complaint or allegati… | – |
| investigation-query | employment-legal | > Ask questions against an open investigation log — what witnesses said, where accounts conflict, what gaps exist, what the strongest evidence is on each issue. Use when… | – |
| investigation-summary | employment-legal | > Draft an audience-specific summary from the privileged investigation memo — HR, leadership, or outside counsel versions. Use when an investigation memo needs to be com… | – |
| leave-tracker | employment-legal | > Check open leaves for deadline alerts and required decisions. Surfaces only the leaves that require an action and explains why — not a status board. Use weekly, or whe… | – |
| log-leave | employment-legal | > Add a new leave to the leave register with the minimum information needed to start tracking deadlines. Use when an employee goes on leave and you want the tracker to w… | – |
| matter-workspace | employment-legal | > Manage matter workspaces — new, list, switch, close, or detach (practice- level). Creates, lists, switches, closes, and detaches the active matter so context from one … | – |
| policy-drafting | employment-legal | > Draft an employment policy with state supplements where law differs across the jurisdictional footprint. Use when the user says "draft a [topic] policy", "we need a po… | – |
| termination-review | employment-legal | > Termination review — high-risk flag detection, severance + release, and final pay timing by jurisdiction. Jurisdiction-specific rules and release consideration periods… | – |
| wage-hour-qa | employment-legal | > Jurisdiction-aware wage/hour and employment Q&A — classification, overtime, meal/rest breaks, leave, final pay — answered for the specific state/country with the contr… | – |
| worker-classification | employment-legal | > Classify a proposed worker engagement — employee, IC, temp, or vendor — by running the applicable jurisdiction tests and flagging misclassification gaps between the in… | – |
| architecture | engineering | Create or evaluate an architecture decision record (ADR). Use when choosing between technologies (e.g., Kafka vs SQS), documenting a design decision with trade-offs and … | – |
| code-review | engineering | Review code changes for security, performance, and correctness. Trigger with a PR URL or diff, "review this before I merge", "is this code safe?", or when checking a cha… | – |
| debug | engineering | Structured debugging session — reproduce, isolate, diagnose, and fix. Trigger with an error message or stack trace, "this works in staging but not prod", "something brok… | – |
| deploy-checklist | engineering | Pre-deployment verification checklist. Use when about to ship a release, deploying a change with database migrations or feature flags, verifying CI status and approvals … | – |
| documentation | engineering | Write and maintain technical documentation. Trigger with "write docs for", "document this", "create a README", "write a runbook", "onboarding guide", or when the user ne… | – |
| incident-response | engineering | Run an incident response workflow — triage, communicate, and write postmortem. Trigger with "we have an incident", "production is down", an alert that needs severity ass… | – |
| standup | engineering | Generate a standup update from recent activity. Use when preparing for daily standup, summarizing yesterday's commits and PRs and ticket moves, formatting work into yest… | – |
| system-design | engineering | Design systems, services, and architectures. Trigger with "design a system for", "how should we architect", "system design for", "what's the right architecture for", or … | – |
| tech-debt | engineering | Identify, categorize, and prioritize technical debt. Trigger with "tech debt", "technical debt audit", "what should we refactor", "code health", or when the user asks ab… | – |
| testing-strategy | engineering | Design test strategies and test plans. Trigger with "how should we test", "test strategy for", "write tests for", "test plan", "what tests do we need", or when the user … | – |
| digest | enterprise-search | Generate a daily or weekly digest of activity across all connected sources. Use when catching up after time away, starting the day and wanting a summary of mentions and … | Apache |
| knowledge-synthesis | enterprise-search | Combines search results from multiple sources into coherent, deduplicated answers with source attribution. Handles confidence scoring based on freshness and authority, a… | Apache |
| search | enterprise-search | Search across all connected sources in one query. Trigger with "find that doc about...", "what did we decide on...", "where was the conversation about...", or when looki… | Apache |
| search-strategy | enterprise-search | Query decomposition and multi-source search orchestration. Breaks natural language questions into targeted searches per source, translates queries into source-specific s… | Apache |
| source-management | enterprise-search | Manages connected MCP sources for enterprise search. Detects available sources, guides users to connect new ones, handles source priority ordering, and manages rate limi… | Apache |
| falco | fastly-agent-toolkit | Lints, tests, simulates, and formats Fastly VCL code using the falco tool. Also serves as the authoritative VCL reference via the falco Go source, which implements Fastl… | MIT |
| fastlike | fastly-agent-toolkit | Runs Fastly Compute WASM binaries locally and serves as the authoritative reference for Compute platform internals. The fastlike source code is highly readable and cover… | MIT |
| fastly | fastly-agent-toolkit | Configures, manages, and debugs the Fastly CDN platform — covering service and backend setup, caching and VCL, security features like DDoS/WAF/NGWAF/rate limiting/bot ma… | MIT |
| fastly-cli | fastly-agent-toolkit | Executes Fastly CLI commands for managing CDN services, Compute deploys, and edge infrastructure. Use when running `fastly` CLI commands, creating or managing Fastly ser… | MIT |
| fastly-fiddle | fastly-agent-toolkit | Use when testing VCL against real Fastly edge infrastructure, writing assertion-based Fiddle tests, producing shareable fiddle URLs for bug reproductions, running VCL in… | MIT |
| fastly-ngwaf | fastly-agent-toolkit | Performs an internal audit of Fastly Next-Gen WAF (NGWAF) workspaces to audit that critical templated protection rules are configured and enabled. Use when auditing NGWA… | MIT |
| fastly-reference-architectures | fastly-agent-toolkit | Curated GitHub repositories demonstrating working reference architectures on the Fastly platform, from single Compute applications to systems combining multiple Fastly p… | MIT |
| fastly-stats | fastly-agent-toolkit | Fastly traffic numbers: cache hit ratio, bandwidth, request counts, status-code and error rates, edge vs origin traffic, real-time requests-per-second, origin latency, p… | MIT |
| viceroy | fastly-agent-toolkit | Runs Fastly Compute WASM applications locally with Viceroy, specifically for Rust and Component Model projects. Use when starting a local Fastly Compute dev server with … | MIT |
| xvcl | fastly-agent-toolkit | Extends Fastly VCL with loops, functions, constants, macros, conditionals, and includes via XVCL — a VCL transpiler that compiles .xvcl files into standard VCL. Use when… | MIT |
| figma-3d-transforms | figma | Add or edit 3D transforms — depth, perspective, z-axis rotation, tilt, isometric, and parallax looks that flat 2D rotation cannot express. Use whenever a request reaches… | – |
| figma-code-connect | figma | Creates and maintains Figma Code Connect template files that map Figma components to code snippets. Use when the user mentions Code Connect, Figma component mapping, des… | – |
| figma-code-workflows | figma | Import or upload local HTML or project files into Figma, choose editable Design frames, runnable Code Layers or standalone Code (also known as Make), and repair imported… | – |
| figma-create-new-file | figma | Always use this skill when the user wants to create a new Figma Design, FigJam, or Slides file. You MUST invoke this skill BEFORE every `create_new_file` tool call. | – |
| figma-design-to-code | figma | **MANDATORY prerequisite** — you MUST invoke this skill BEFORE calling the `get_design_context` Figma MCP tool. You MUST trigger this skill whenever the user wants to im… | – |
| figma-generate-design | figma | Use this skill alongside figma-use when the task involves translating an application page, view, or multi-section layout into Figma. Triggers: 'write to Figma', 'create … | – |
| figma-generate-diagram | figma | MANDATORY prerequisite — load this skill BEFORE every `generate_diagram` tool call. NEVER call `generate_diagram` directly without loading this skill first. Trigger when… | – |
| figma-generate-library | figma | Build or update a professional-grade design system in Figma from a codebase. Use when the user wants to create variables/tokens, build component libraries, create indivi… | – |
| figma-generative-plugins | figma | **MANDATORY prerequisite** — load this skill before calling `create_generative_plugin` or `update_generative_plugin`. Use when the user asks to create, author, change, f… | – |
| figma-implement-motion | figma | Translates Figma motion and animations into production-ready application code. Use when implementing animation/motion from a Figma design — user mentions "implement this… | – |
| figma-shaders | figma | **MANDATORY prerequisite** — load this skill before calling `create_shader` or `update_shader`. Use when the user asks to create, author, change, fix, or iterate on a sh… | – |
| figma-spec | figma | This skill is required to create, read, edit, review, or comment on Figma specs. You must read it when working on a PRD, brief, RFC or any kind of document in either a s… | – |
| figma-swiftui | figma | SwiftUI ↔ Figma translation. Use whenever the user mentions Swift, SwiftUI, iOS, iPhone, or iPad — in EITHER direction — translating a Figma design into SwiftUI (design … | – |
| figma-use | figma | **MANDATORY prerequisite** — you MUST invoke this skill BEFORE every `use_figma` tool call. NEVER call `use_figma` directly without loading this skill first. Skipping it… | – |
| figma-use-figjam | figma | This skill helps agents use Figma's use_figma MCP tool in the FigJam context. Can be used alongside figma-use which has foundational context for using the use_figma tool. | – |
| figma-use-motion | figma | Motion / animation context for the `use_figma` MCP tool — animating Figma nodes via manual keyframes, animation styles, easing, and timeline duration. Load alongside fig… | – |
| figma-use-slides | figma | This skill helps agents use Figma's use_figma MCP tool in the Slides context. Can be used alongside figma-use which has foundational context for using the use_figma tool. | – |
| audit-support | finance | Support SOX 404 compliance with control testing methodology, sample selection, and documentation standards. Use when generating testing workpapers, selecting audit sampl… | Apache |
| close-management | finance | Manage the month-end close process with task sequencing, dependencies, and status tracking. Use when planning the close calendar, tracking close progress, identifying bl… | Apache |
| financial-statements | finance | Generate financial statements (income statement, balance sheet, cash flow) with period-over-period comparison and variance analysis. Use when preparing a monthly or quar… | Apache |
| journal-entry | finance | Prepare journal entries with proper debits, credits, and supporting detail. Use when booking month-end accruals (AP, payroll, prepaid), recording depreciation or amortiz… | Apache |
| journal-entry-prep | finance | Prepare journal entries with proper debits, credits, and supporting documentation for month-end close. Use when booking accruals, prepaid amortization, fixed asset depre… | Apache |
| reconciliation | finance | Reconcile accounts by comparing GL balances to subledgers, bank statements, or third-party data. Use when performing bank reconciliations, GL-to-subledger recs, intercom… | Apache |
| sox-testing | finance | Generate SOX sample selections, testing workpapers, and control assessments. Use when planning quarterly or annual SOX 404 testing, pulling a sample for a control (reven… | Apache |
| variance-analysis | finance | Decompose financial variances into drivers with narrative explanations and waterfall analysis. Use when analyzing budget vs. actual, period-over-period changes, revenue … | Apache |
| comp-analysis | human-resources | Analyze compensation — benchmarking, band placement, and equity modeling. Trigger with "what should we pay a [role]", "is this offer competitive", "model this equity gra… | – |
| draft-offer | human-resources | Draft an offer letter with comp details and terms. Use when a candidate is ready for an offer, assembling a total comp package (base, equity, signing bonus), writing the… | – |
| interview-prep | human-resources | Create structured interview plans with competency-based questions and scorecards. Trigger with "interview plan for", "interview questions for", "how should we interview"… | – |
| onboarding | human-resources | Generate an onboarding checklist and first-week plan for a new hire. Use when someone has a start date coming up, building the pre-start task list (accounts, equipment, … | – |
| org-planning | human-resources | Headcount planning, org design, and team structure optimization. Trigger with "org planning", "headcount plan", "team structure", "reorg", "who should we hire next", or … | – |
| people-report | human-resources | Generate headcount, attrition, diversity, or org health reports. Use when pulling a headcount snapshot for leadership, analyzing turnover trends by team, preparing diver… | – |
| performance-review | human-resources | Structure a performance review with self-assessment, manager template, and calibration prep. Use when review season kicks off and you need a self-assessment template, wr… | – |
| policy-lookup | human-resources | Find and explain company policies in plain language. Trigger with "what's our PTO policy", "can I work remotely from another country", "how do expenses work", or any pla… | – |
| recruiting-pipeline | human-resources | Track and manage recruiting pipeline stages. Trigger with "recruiting update", "candidate pipeline", "how many candidates", "hiring status", or when the user discusses s… | – |
| customer-360 | intercom | Build a comprehensive customer profile from Intercom data, including conversation history, account context, and interaction timeline. Use when the user asks to \"look up… | MIT |
| install-cli | intercom | Install and authenticate the Intercom CLI (`@intercom/cli`) — a command-line tool for managing Intercom workspaces, designed for both human operators and AI agents. Use … | MIT |
| install-messenger | intercom | Install the Intercom Messenger on a website or web application with secure JWT-based identity verification. Generates backend and frontend code for React, Next.js, Vue.j… | MIT |
| intercom-analysis | intercom | Analyze Intercom conversations to identify support patterns, investigate customer issues, and look up contacts and companies. Use when the user asks to \"analyze convers… | MIT |
| buyer-list | investment-banking | Build and organize a universe of potential acquirers for sell-side M&A processes. Identifies strategic and financial buyers, assesses fit, and prioritizes outreach. Use … | – |
| cim-builder | investment-banking | Structure and draft a Confidential Information Memorandum for sell-side M&A processes. Organizes company information into a professional, investor-ready document with co… | – |
| datapack-builder | investment-banking | Build professional financial services data packs from various sources including CIMs, offering memorandums, SEC filings, web search, or MCP servers. Extract, normalize, … | – |
| deal-tracker | investment-banking | Track multiple live deals with milestones, deadlines, action items, and status updates. Maintains a deal pipeline view and surfaces upcoming deadlines and overdue items.… | – |
| fsi-strip-profile | investment-banking | Creates professional investment banking strip profiles (company profiles) for pitch books, deal materials, and client presentations. Generates 1-4 information-dense slid… | – |
| merger-model | investment-banking | Build accretion/dilution analysis for M&A transactions. Models pro forma EPS impact, synergy sensitivities, and purchase price allocation. Use when evaluating a potentia… | – |
| pitch-deck | investment-banking | Populates investment banking pitch deck templates with data from source files. Use when: user provides a PowerPoint template to fill in, user has source data (Excel/CSV)… | – |
| process-letter | investment-banking | Draft process letters and bid instructions for sell-side M&A processes. Covers initial indication of interest (IOI) instructions, final bid procedures, and management me… | – |
| teaser | investment-banking | Draft anonymous one-page company teasers for sell-side M&A processes. Creates a compelling summary without revealing the company's identity, designed to gauge buyer inte… | – |
| cease-desist | ip-legal | > Draft a cease-and-desist letter (send mode) or triage one you received (receive mode). Use when asserting your rights against an infringer with a demand letter calibra… | – |
| clearance | ip-legal | > Trademark clearance first pass — knockout + similar-marks check producing a flag list, not a clearance opinion. Use when a new mark is proposed, when asked whether a m… | – |
| cold-start-interview | ip-legal | > Run the cold-start interview to learn your IP practice and write your practice profile. Use on first install when the practice profile is missing or still contains pla… | – |
| customize | ip-legal | > Guided customization of your IP practice profile — change one thing without re-running the whole cold-start interview. Adjust risk posture, escalation contacts, portfo… | – |
| fto-triage | ip-legal | > Freedom-to-operate triage — a structured first look at potentially blocking patents, not an FTO opinion. Use when a product, process, or feature is being evaluated for… | – |
| infringement-triage | ip-legal | > Infringement triage across trademark, copyright, patent, and trade secret — a flag list with the factors cutting each way, not a finding. Use when assessing whether so… | – |
| invention-intake | ip-legal | > Invention disclosure first-pass screen — novelty, obviousness, §101 eligibility, bar dates, detectability, and strategic value. Use when an invention disclosure comes … | – |
| ip-clause-review | ip-legal | > Review the IP clauses in an agreement — assignment, ownership, license grants, warranties, indemnities. Use when reviewing IP terms in employment, consulting, SOW, ven… | – |
| matter-workspace | ip-legal | > Manage matter workspaces — create, list, switch, close, or detach the active matter. Use in multi-client private practice to keep one client's context separate from an… | – |
| oss-review | ip-legal | > Open source license compliance check for a dependency list, a single library, or outbound code. Use when reviewing a manifest, SBOM, or repo for copyleft obligations a… | – |
| portfolio | ip-legal | > Track the IP portfolio — registrations, renewals, maintenance fees, and use declarations. Use when checking what's renewing, adding or updating an asset, recording a m… | – |
| takedown | ip-legal | > Draft a DMCA takedown notice, triage one you received, or draft a §512(g) counter-notice. Use when asserting copyright through a §512(c)(3) takedown with the fair-use … | – |
| brief | legal | Generate contextual briefings for legal work — daily summary, topic research, or incident response. Use when starting your day and need a scan of legal-relevant items ac… | Apache |
| compliance-check | legal | Run a compliance check on a proposed action, product feature, or business initiative, surfacing applicable regulations, required approvals, and risk areas. Use when laun… | Apache |
| legal-response | legal | Generate a response to a common legal inquiry using configured templates, with built-in escalation checks for situations that shouldn't use a templated reply. Use when r… | Apache |
| legal-risk-assessment | legal | Assess and classify legal risks using a severity-by-likelihood framework with escalation criteria. Use when evaluating contract risk, assessing deal exposure, classifyin… | Apache |
| meeting-briefing | legal | Prepare structured briefings for meetings with legal relevance and track resulting action items. Use when preparing for contract negotiations, board meetings, compliance… | Apache |
| review-contract | legal | Review a contract against your organization's negotiation playbook — flag deviations, generate redlines, provide business impact analysis. Use when reviewing vendor or c… | Apache |
| signature-request | legal | Prepare and route a document for e-signature — run a pre-signature checklist, configure signing order, and send for execution. Use when a contract is finalized and ready… | Apache |
| triage-nda | legal | Rapidly triage an incoming NDA and classify it as GREEN (standard approval), YELLOW (counsel review), or RED (full legal review). Use when a new NDA arrives from sales o… | Apache |
| vendor-check | legal | Check the status of existing agreements with a vendor across all connected systems — CLM, CRM, email, and document storage — with gap analysis and upcoming deadlines. Us… | Apache |
| auto-updater | legal-builder-hub | > Check installed community skills for updates. Shows a diff and requires explicit approval before applying. Use when the user says "check for updates", "update my skill… | – |
| cold-start-interview | legal-builder-hub | > Practice-profile interview that recommends and installs a starter pack of community legal skills. This IS the cold start for the whole ecosystem — it asks what kind of… | – |
| customize | legal-builder-hub | > Guided customization of your Legal Builder Hub profile — change one thing without re-running the whole cold-start interview. Adjust practice profile, installed starter… | – |
| disable | legal-builder-hub | > Disable a community skill installed through the hub without removing its files. Use when the user wants to temporarily quiet a community skill ("disable [skill]"), sto… | – |
| registry-browser | legal-builder-hub | > Search watched registries for community legal skills, showing matches with descriptions and offering to show the full SKILL.md before install. Use when the user says "… | – |
| related-skills-surfacer | legal-builder-hub | > Suggest community skills based on recent activity in other plugins. Checks whether the community has built something relevant to a task and mentions it once, non-intru… | – |
| skill-installer | legal-builder-hub | > Install a community skill from a watched registry. Reads the allowlist first, fetches, shows the RAW SKILL.md (not just a summary), runs structural trust checks, runs … | – |
| skill-manager | legal-builder-hub | > Reference: detailed uninstall, disable, and re-enable workflows for community skills installed via the legal builder hub. Safe by default — refuses to touch first-part… | – |
| skills-qa | legal-builder-hub | > Evaluate a skill against the Legal Skill Design Framework — thirteen design parameters (including trust-surface, freshness, schema validation, and conflict detection),… | – |
| uninstall | legal-builder-hub | > Uninstall a community skill that was installed via the hub. Confirms before deleting files, refuses to touch first-party plugin skills, and logs every action. Use when… | – |
| build-guide | legal-clinic | > Help a clinic supervisor author a practice-area guide that configures how student-facing skills behave — intake questions, pedagogy posture (assist / guide / teach), r… | – |
| client-comms-log | legal-clinic | > Log a client communication — call, email, text, letter, in-person, voicemail. Append-only per-case record with dated entries, direction, medium, summary, action items.… | – |
| client-intake | legal-clinic | > Structured intake — practice-area templates, cross-area issue spotting, conflict flags, and triage classification. Produces a formatted case summary the student analyz… | – |
| client-letter | legal-clinic | > Routine client correspondence from templates — appointment confirmations, document requests, brief "we filed it" updates. Plain language, required elements, supervisio… | – |
| cold-start-interview | legal-clinic | > Professor's one-time clinic setup — practice areas, jurisdiction, supervision style (formal review queue / configurable flags / lighter-touch), and handbook/rules uplo… | – |
| customize | legal-clinic | > Guided customization of your legal clinic profile — change one thing without re-running the whole cold-start interview. Adjust clinic profile, jurisdiction, supervisio… | – |
| deadlines | legal-clinic | > Track case deadlines — add, cross-case rollup report, update, complete, close. Warns at configurable thresholds (default 14/7/3/1 days); overdue items stay flagged unt… | – |
| draft | legal-clinic | > First draft of a common clinic document — practice-area templates (asylum applications, eviction answers, protective order petitions, demand letters), jurisdiction-awa… | – |
| form-generation | legal-clinic | > Reference: DEPRECATED — use `/draft` instead. This skill has been folded into the draft skill, which handles practice-area document generation including form populatio… | – |
| memo | legal-clinic | > IRAC-scaffolded case analysis memo with research gaps flagged — the scaffold, not the analysis. Rule blocks are RESEARCH NEEDED, Application is STUDENT ANALYSIS prompt… | – |
| plain-language-letters | legal-clinic | > Reference: DEPRECATED — use `/client-letter` for routine correspondence or `/status client` for substantive updates. Split into two more focused skills during the v2 r… | – |
| ramp | legal-clinic | > Student semester onboarding — clinic procedures, tool walkthrough, practice exercises before real cases. Reads the handbook the professor uploaded at setup and teaches… | – |
| research-start | legal-clinic | > Research roadmap for a legal issue — statutes to check, case law areas to investigate, regulatory frameworks, Westlaw search terms. Leads and frameworks, NOT authorita… | – |
| semester-handoff | legal-clinic | > End-of-semester case handoff memos — the mirror of /ramp. Produces per-case transition memos and a cohort summary so the departing cohort hands work to the incoming co… | – |
| status | legal-clinic | > Case status summary by audience — client-facing (plain language), internal (for the professor), or court-ready (formal caption format per local rules). Same facts, dif… | – |
| supervisor-review-queue | legal-clinic | > Professor's review queue — student output waits here for professor approval before going to clients or courts. Only active if "formal review queue" supervision style w… | – |
| brief-section-drafter | litigation-legal | Draft a brief section in house style, consistent with the case theory — every fact cited, every case checked, every argument tied to the theory. Use when the user says "… | – |
| chronology | litigation-legal | Build or update a chronology from declared document sources and uploads — dated events extracted, de-duped, and tagged by significance per the matter theory. Use when th… | – |
| claim-chart | litigation-legal | Build or review an element chart — a patent claim chart (infringement, invalidity, or review) or a civil element chart for any cause of action or defense — with every ce… | – |
| cold-start-interview | litigation-legal | House cold-start for the litigation plugin — branches by role (in-house, firm associate, solo) and side (plaintiff, defense, both), captures risk calibration, landscape,… | – |
| customize | litigation-legal | > Guided customization of your litigation practice profile — change one thing without re-running the whole cold-start interview. Adjust practice role, side (plaintiff / … | – |
| demand-draft | litigation-legal | Draft a demand letter from a completed intake, gated on a privilege / FRE 408 / waiver / admission checklist, with a .docx output, post-send checklist, and an offer to c… | – |
| demand-intake | litigation-legal | Pre-drafting context gathering for a demand letter — parties, facts, basis, leverage, BATNA, and privilege filters — written to a structured intake.md the demand-draft s… | – |
| demand-received | litigation-legal | Triage an inbound demand letter — extract fields, cross-check the portfolio, assess merit, present response options with a recommendation, and hand off to matter-intake … | – |
| deposition-prep | litigation-legal | Build a deposition outline for a witness — pull their documents from the eDiscovery platform, organize topics around the case theory, and surface impeachment material. U… | – |
| legal-hold | litigation-legal | Issue, refresh, release, or report on legal holds — drafts the hold notice as .docx, updates legal_hold fields in _log.yaml, and calendars the next refresh. Use when the… | – |
| matter-briefing | litigation-legal | Deep briefing on one matter — current posture, what's changed, next deadline, open questions, and a risk re-assessment check, ready before a GC update or outside counsel… | – |
| matter-close | litigation-legal | Close a matter — capture outcome, final exposure, and lessons, then archive it out of the active portfolio without deleting the record. Use when the user wants to close … | – |
| matter-intake | litigation-legal | Intake a new matter — uniform questions covering identification, conflicts, source, risk triage, materiality, outside counsel, owners, legal hold, and key dates; writes … | – |
| matter-update | litigation-legal | Append a dated event to a matter's history file and refresh the log row — captures new developments, status changes, risk re-assessments, deadline shifts, and settlement… | – |
| matter-workspace | litigation-legal | Manage matter workspaces for multi-client practices — create, list, switch, close, or detach the active matter. Use when the user wants to create a new matter workspace,… | – |
| oc-status | litigation-legal | Generate weekly status-request email drafts to outside counsel across the active portfolio — markdown per matter, plus Gmail drafts when the MCP is available. Use when t… | – |
| portfolio-status | litigation-legal | Roll up the portfolio from _log.yaml — risk distribution, upcoming deadlines, stale matters, materiality totals, stage distribution, and flagged anomalies. Use when the … | – |
| privilege-log-review | litigation-legal | First-pass privilege log review — make the obvious privilege calls and flag the hard ones for attorney review without making close calls. Use when the user says "review … | – |
| subpoena-triage | litigation-legal | Triage a subpoena served on the company — classify it, analyze scope/burden/privilege, cross-check the portfolio, and produce an objections framework, compliance plan, a… | – |
| brand-review | marketing | Review content against your brand voice, style guide, and messaging pillars, flagging deviations by severity with specific before/after fixes. Use when checking a draft … | Apache |
| campaign-plan | marketing | Generate a full campaign brief with objectives, audience, messaging, channel strategy, content calendar, and success metrics. Use when planning a product launch, lead-ge… | Apache |
| competitive-brief | marketing | Research competitors and generate a positioning and messaging comparison with content gaps, opportunities, and threats. Use when building sales battlecards, when finding… | Apache |
| content-creation | marketing | Draft marketing content across channels — blog posts, social media, email newsletters, landing pages, press releases, and case studies. Use when writing any marketing co… | Apache |
| draft-content | marketing | Draft blog posts, social media, email newsletters, landing pages, press releases, and case studies with channel-specific formatting and SEO recommendations. Use when wri… | Apache |
| email-sequence | marketing | Design and draft multi-email sequences with full copy, timing, branching logic, exit conditions, and performance benchmarks. Use when building onboarding, lead nurture, … | Apache |
| performance-report | marketing | Build a marketing performance report with key metrics, trend analysis, wins and misses, and prioritized optimization recommendations. Use when wrapping a campaign, when … | Apache |
| seo-audit | marketing | Run a comprehensive SEO audit — keyword research, on-page analysis, content gaps, technical checks, and competitor comparison. Use when assessing a site's SEO health, wh… | Apache |
| ab-testing | marketing-skills | When the user wants to plan, design, or implement an A/B test or experiment, or build a growth experimentation program. Also use when the user mentions "A/B test," "spli… | MIT |
| ad-creative | marketing-skills | When the user wants to generate, iterate, or scale ad creative — headlines, descriptions, primary text, or full ad variations — for any paid advertising platform. Also u… | MIT |
| ads | marketing-skills | When the user wants help with paid advertising campaigns on Google Ads, Meta (Facebook/Instagram), LinkedIn, Twitter/X, or other ad platforms. Also use when the user men… | MIT |
| ai-seo | marketing-skills | When the user wants to optimize content for AI search engines, get cited by LLMs, or appear in AI-generated answers. Also use when the user mentions 'AI SEO,' 'AEO,' 'GE… | MIT |
| analytics | marketing-skills | When the user wants to set up, improve, or audit analytics tracking and measurement. Also use when the user mentions "set up tracking," "GA4," "Google Analytics," "conve… | MIT |
| aso | marketing-skills | When the user wants to audit or optimize an App Store or Google Play listing. Also use when the user mentions 'ASO audit,' 'app store optimization,' 'optimize my app lis… | MIT |
| churn-prevention | marketing-skills | When the user wants to reduce churn, build cancellation flows, set up save offers, recover failed payments, or implement retention strategies. Also use when the user men… | MIT |
| co-marketing | marketing-skills | When the user wants to find co-marketing partners, plan joint campaigns, or brainstorm partnership opportunities. Use when the user says 'co-marketing,' 'partner marketi… | MIT |
| cold-email | marketing-skills | Write B2B cold emails and follow-up sequences that get replies. Use when the user wants to write cold outreach emails, prospecting emails, cold email campaigns, sales de… | MIT |
| community-marketing | marketing-skills | Build and leverage online communities to drive product growth and brand loyalty. Use when the user wants to create a community strategy, grow a Discord or Slack communit… | MIT |
| competitor-profiling | marketing-skills | When the user wants to research, profile, or analyze competitors from their URLs. Also use when the user mentions 'competitor profile,' 'competitor research,' 'competito… | MIT |
| competitors | marketing-skills | When the user wants to create competitor comparison or alternative pages for SEO and sales enablement. Also use when the user mentions 'alternative page,' 'vs page,' 'co… | MIT |
| content-strategy | marketing-skills | When the user wants to plan a content strategy, decide what content to create, or figure out what topics to cover. Also use when the user mentions "content strategy," "w… | MIT |
| copy-editing | marketing-skills | When the user wants to edit, review, or improve existing marketing copy, or refresh outdated content. Also use when the user mentions 'edit this copy,' 'review my copy,'… | MIT |
| copywriting | marketing-skills | When the user wants to write, rewrite, or improve marketing copy for any page — including homepage, landing pages, pricing pages, feature pages, about pages, or product … | MIT |
| cro | marketing-skills | When the user wants to optimize, improve, or increase conversions on any marketing page or form — including homepage, landing pages, pricing pages, feature pages, lead c… | MIT |
| customer-research | marketing-skills | When the user wants to conduct, analyze, or synthesize customer research. Use when the user mentions "customer research," "ICP research," "talk to customers," "analyze t… | MIT |
| directory-submissions | marketing-skills | When the user wants to submit their product to startup, SaaS, AI, agent, MCP, no-code, or review directories for backlinks, domain rating, and discovery. Also use when t… | MIT |
| emails | marketing-skills | When the user wants to create or optimize an email sequence, drip campaign, automated email flow, or lifecycle email program. Also use when the user mentions "email sequ… | MIT |
| free-tools | marketing-skills | When the user wants to plan, evaluate, or build a free tool for marketing purposes — lead generation, SEO value, or brand awareness. Also use when the user mentions "eng… | MIT |
| image | marketing-skills | When the user wants to create, generate, edit, or optimize images for marketing — blog heroes, social graphics, product mockups, profile banners, listing visuals, or bra… | MIT |
| launch | marketing-skills | When the user wants to plan a product launch, feature announcement, or release strategy. Also use when the user mentions 'launch,' 'Product Hunt,' 'feature release,' 'an… | MIT |
| lead-magnets | marketing-skills | When the user wants to create, plan, or optimize a lead magnet for email capture or lead generation. Also use when the user mentions "lead magnet," "gated content," "con… | MIT |
| marketing-ideas | marketing-skills | When the user needs marketing ideas, inspiration, or strategies for their SaaS or software product. Also use when the user asks for 'marketing ideas,' 'growth ideas,' 'h… | MIT |
| marketing-psychology | marketing-skills | When the user wants to apply psychological principles, mental models, or behavioral science to marketing. Also use when the user mentions 'psychology,' 'mental models,' … | MIT |
| onboarding | marketing-skills | When the user wants to optimize post-signup onboarding, user activation, first-run experience, or time-to-value. Also use when the user mentions "onboarding flow," "acti… | MIT |
| paywalls | marketing-skills | When the user wants to create or optimize in-app paywalls, upgrade screens, upsell modals, or feature gates. Also use when the user mentions "paywall," "upgrade screen,"… | MIT |
| popups | marketing-skills | When the user wants to create or optimize popups, modals, overlays, slide-ins, or banners for conversion purposes. Also use when the user mentions "exit intent," "popup … | MIT |
| pricing | marketing-skills | When the user wants help with pricing decisions, packaging, or monetization strategy. Also use when the user mentions 'pricing,' 'pricing tiers,' 'freemium,' 'free trial… | MIT |
| product-marketing | marketing-skills | When the user wants to create or update their product marketing context document. Also use when the user mentions 'product context,' 'marketing context,' 'set up context… | MIT |
| programmatic-seo | marketing-skills | When the user wants to create SEO-driven pages at scale using templates and data. Also use when the user mentions "programmatic SEO," "template pages," "pages at scale,"… | MIT |
| referrals | marketing-skills | When the user wants to create, optimize, or analyze a referral program, affiliate program, or word-of-mouth strategy. Also use when the user mentions 'referral,' 'affili… | MIT |
| revops | marketing-skills | When the user wants help with revenue operations, lead lifecycle management, or marketing-to-sales handoff processes. Also use when the user mentions 'RevOps,' 'revenue … | MIT |
| sales-enablement | marketing-skills | When the user wants to create sales collateral, pitch decks, one-pagers, objection handling docs, or demo scripts. Also use when the user mentions 'sales deck,' 'pitch d… | MIT |
| schema | marketing-skills | When the user wants to add, fix, or optimize schema markup and structured data on their site. Also use when the user mentions "schema markup," "structured data," "JSON-L… | MIT |
| seo-audit | marketing-skills | When the user wants to audit, review, or diagnose SEO issues on their site. Also use when the user mentions "SEO audit," "technical SEO," "why am I not ranking," "SEO is… | MIT |
| signup | marketing-skills | When the user wants to optimize signup, registration, account creation, or trial activation flows. Also use when the user mentions "signup conversions," "registration fr… | MIT |
| site-architecture | marketing-skills | When the user wants to plan, map, or restructure their website's page hierarchy, navigation, URL structure, or internal linking. Also use when the user mentions "sitemap… | MIT |
| social | marketing-skills | When the user wants help creating, scheduling, or optimizing social media content for LinkedIn, Twitter/X, Instagram, TikTok, Facebook, or other platforms. Also use when… | MIT |
| video | marketing-skills | When the user wants to create, generate, or produce video content using AI tools or programmatic frameworks. Also use when the user mentions 'video production,' 'AI vide… | MIT |
| miro-code-explain-on-board | miro | Use when the user wants to explain or visualize a codebase on a Miro board — produces a minimal, notation-correct set of architecture / structure / behavior diagrams (fl… | MIT |
| miro-code-review | miro | Use when the user wants to create a visual code review on a Miro board from a pull/merge request (GitHub, GitLab, or any forge), local uncommitted changes, or a branch c… | MIT |
| miro-code-spec | miro | Use when the user wants to extract a Miro board's specs (documents, diagrams, prototypes, tables, frames, images) to local `.miro/specs/` files for AI-assisted planning … | MIT |
| brand-mention-monitor | nimble | Scans Reddit, X, LinkedIn, Instagram, TikTok, YouTube, blogs, news, and review platforms\nfor brand mentions — scoring each across four dimensions (reach, velocity, sent… | MIT |
| company-deep-dive | nimble | Use this skill ANY TIME the user asks about a specific company. Triggers:\n\"tell me about [company]\", \"research [company]\", \"what does [company] do\",\n\"who is [co… | MIT |
| competitor-intel | nimble | Searches the live web via Nimble APIs to monitor competitors and produce a\nstructured intelligence briefing. Runs parallel searches for news, product\nlaunches, hiring … | MIT |
| competitor-positioning | nimble | Tracks how competitors position themselves online — scrapes homepages,\nfeatures, pricing, and blogs to extract messaging, value props, CTAs, and\npricing models. Compar… | MIT |
| healthcare-providers-enrich | nimble | Fills gaps in existing healthcare practitioner lists — adds missing phone numbers,\ncredentials, specialties, contact info, education, reviews, and regulatory data.\n\nT… | MIT |
| healthcare-providers-extract | nimble | Extracts structured practitioner data from healthcare practice websites.\nReturns names, credentials, specialties, contact info, and education for\nevery provider on a p… | MIT |
| healthcare-providers-verify | nimble | Validates practitioner credentials and license status against the NPI registry.\nCross-references specialties, credentials, and practice addresses against\nofficial reco… | MIT |
| launch-monitor | nimble | Monitors press, social, developer communities, and competitor channels from any point around\na product launch — tracking sentiment, flagging mischaracterizations, surfa… | MIT |
| local-places | nimble | Discovers, enriches, and scores local businesses in any neighborhood using\nNimble Web Search Agents (WSAs) and web data. Returns a structured, ranked\nlist with confide… | MIT |
| market-finder | nimble | Discovers all businesses of a given type in any geography using Nimble\nWSAs. Two modes: Discovery finds businesses from scratch; Audit compares\na user's existing list … | MIT |
| meeting-prep | nimble | Researches meeting attendees and their companies before any meeting using\nreal-time web data. Surfaces roles, recent activity, company context, and\ntalking points — th… | MIT |
| nimble-databricks-data-products | nimble | Builds Databricks data products from live web data, end to end: discovers the right Nimble\nweb-data agents, scrapes into Delta tables, and produces an AI/BI dashboard a… | MIT |
| nimble-web-expert | nimble | Get web data now — fast, incremental, immediately responsive to what the user needs.\nThe only way Claude can access live websites.\n\nUSE FOR:\n- Fetching any URL or re… | MIT |
| seo-intel | nimble | SEO intelligence toolkit covering the full lifecycle via live web data:\nkeyword research, rank tracking, site audits, content gap analysis,\ncompetitor keyword reverse-… | MIT |
| talent-sourcing | nimble | Finds qualified candidates for a role by searching LinkedIn, Indeed, GitHub,\nand other professional platforms using Nimble Web Search Agents. Accepts a\njob description… | MIT |
| notion-api | notion | Search, read, and write Notion pages, databases, and blocks. Use this whenever the user wants to find a page in Notion, read a database, add a row, create or append cont… | – |
| capacity-plan | operations | Plan resource capacity — workload analysis and utilization forecasting. Use when heading into quarterly planning, the team feels overallocated and you need the numbers, … | – |
| change-request | operations | Create a change management request with impact analysis and rollback plan. Use when proposing a system or process change that needs approval, preparing a change record f… | – |
| compliance-tracking | operations | Track compliance requirements and audit readiness. Trigger with "compliance", "audit prep", "SOC 2", "ISO 27001", "GDPR", "regulatory requirement", or when the user need… | – |
| process-doc | operations | Document a business process — flowcharts, RACI, and SOPs. Use when formalizing a process that lives in someone's head, building a RACI to clarify who owns what, writing … | – |
| process-optimization | operations | Analyze and improve business processes. Trigger with "this process is slow", "how can we improve", "streamline this workflow", "too many steps", "bottleneck", or when th… | – |
| risk-assessment | operations | Identify, assess, and mitigate operational risks. Trigger with "what are the risks", "risk assessment", "risk register", "what could go wrong", or when the user is evalu… | – |
| runbook | operations | Create or update an operational runbook for a recurring task or procedure. Use when documenting a task that on-call or ops needs to run repeatably, turning tribal knowle… | – |
| status-report | operations | Generate a status report with KPIs, risks, and action items. Use when writing a weekly or monthly update for leadership, summarizing project health with green/yellow/red… | – |
| vendor-review | operations | Evaluate a vendor — cost analysis, risk assessment, and recommendation. Use when reviewing a new vendor proposal, deciding whether to renew or replace a contract, compar… | – |
| view-pdf | pdf-viewer | Interactive PDF viewer. Use when the user wants to open, show, or view a PDF and collaborate on it visually — annotate, highlight, stamp, fill form fields, place signatu… | Apache |
| mysql | planetscale | Plan and review MySQL/InnoDB schema, indexing, query tuning, transactions, and operations. Use when creating or modifying MySQL tables, indexes, or queries; diagnosing s… | Apache |
| neki | planetscale | Overview and information about Neki, the sharded Postgres product by PlanetScale. Load when working with Neki-related tasks and the need to scale or shard postgres. Load… | Apache |
| postgres | planetscale | PostgreSQL best practices, query optimization, connection troubleshooting, and performance improvement. Load when working with Postgres databases. | Apache |
| vitess | planetscale | Vitess best practices, query optimization, and connection troubleshooting for PlanetScale Vitess databases. Load when working with Vitess databases, sharding, VSchema co… | Apache |
| cold-start-interview | privacy-legal | > Run the cold-start interview — learns your privacy practice and writes CLAUDE.md from your policy, DPA template, and a reference PIA. Use on first run, when CLAUDE.md … | – |
| customize | privacy-legal | > Guided customization of your privacy practice profile — change one thing without re-running the whole cold-start interview. Adjust risk posture, escalation contacts, D… | – |
| dpa-review | privacy-legal | > Review a Data Processing Agreement against your DPA playbook — auto-detects whether you're processor or controller and applies the right half of the playbook. Use when… | – |
| dsar-response | privacy-legal | > Walk through a Data Subject Access Request (or deletion, portability, correction request) and draft the response — verify identity, locate data system-by-system, asses… | – |
| matter-workspace | privacy-legal | > Manage matter workspaces — create, list, switch, close, or detach (practice-level). Keeps one client or engagement's context separate from every other for multi-client… | – |
| pia-generation | privacy-legal | > Generate a Privacy Impact Assessment in house format for a new feature, product, or processing activity, using the structure learned from your seed PIA. Use when the u… | – |
| policy-monitor | privacy-legal | > Keep the privacy policy current with practice. Two modes: weekly sweep of saved PIAs, DPA reviews, and triage results to find policy drift; or direct query for a propo… | – |
| reg-gap-analysis | privacy-legal | > Diff a new or changed regulation against current privacy policy and practice — outputs a gap list and a remediation plan with owners and dates. Use when a new reg drop… | – |
| use-case-triage | privacy-legal | > Quickly determine whether a processing activity needs a PIA, a mandatory GDPR DPIA, or can proceed — surfaces privacy policy conflicts and routes to the right next ste… | – |
| cold-start-interview | product-legal | > Cold-start interview — connects to your launch tracker, reads past reviews, learns your risk calibration. Use on fresh install, when onboarding product counsel, or whe… | – |
| customize | product-legal | > Guided customization of your product counsel practice profile — change one thing without re-running the whole cold-start interview. Adjust risk calibration, escalation… | – |
| feature-risk-assessment | product-legal | > Deeper risk assessment for a single feature or product area when the launch review found something that needs more than a line item. Structured analysis: what could go… | – |
| is-this-a-problem | product-legal | > Fast "is this a problem?" answer for the quick Slack question — pattern-matches against your calibration. Use when the user says "is this a problem", "quick question",… | – |
| launch-review | product-legal | > Full launch review against your framework and risk calibration. Use when the user says "review this launch", "legal review for [feature]", "can we ship this", "what ar… | – |
| marketing-claims-review | product-legal | > Review marketing copy for claims that need substantiation, reframing, or cutting. Use when the user says "review this marketing copy", "check these claims", "can we sa… | – |
| matter-workspace | product-legal | > Manage matter workspaces — new, list, switch, close, or detach (practice-level). Use when working across multiple clients or matters in private practice and you need t… | – |
| competitive-brief | product-management | Create a competitive analysis brief for one or more competitors or a feature area. Use when informing product strategy or feature prioritization, building sales battle c… | Apache |
| metrics-review | product-management | Review and analyze product metrics with trend analysis and actionable insights. Use when running a weekly, monthly, or quarterly metrics review, investigating a sudden s… | Apache |
| product-brainstorming | product-management | Brainstorm product ideas, explore problem spaces, and challenge assumptions as a thinking partner. Use when exploring a new opportunity, generating solutions to a produc… | Apache |
| roadmap-update | product-management | Update, create, or reprioritize your product roadmap. Use when adding a new initiative and deciding what moves to make room, shifting priorities after new information co… | Apache |
| sprint-planning | product-management | Plan a sprint — scope work, estimate capacity, set goals, and draft a sprint plan. Use when kicking off a new sprint, sizing a backlog against team availability (account… | Apache |
| stakeholder-update | product-management | Generate a stakeholder update tailored to audience and cadence. Use when writing a weekly or monthly status for leadership, announcing a launch, escalating a risk or blo… | Apache |
| synthesize-research | product-management | Synthesize user research from interviews, surveys, and feedback into structured insights. Use when you have a pile of interview notes, survey responses, or support ticke… | Apache |
| write-spec | product-management | Write a feature spec or PRD from a problem statement or feature idea. Use when turning a vague idea or user request into a structured document, scoping a feature with go… | Apache |
| product-tracking-audit-current-tracking | product-tracking-skills | Reverse-engineer the current state of analytics tracking from a codebase. Scans for SDK calls, identity management, and instrumentation patterns to produce a factual inv… | MIT |
| product-tracking-business-case | product-tracking-skills | Write a business case for adding product telemetry and analytics to a product. Produces a concise, stakeholder-ready document explaining what telemetry enables, what you… | MIT |
| product-tracking-design-tracking-plan | product-tracking-skills | Design an opinionated target tracking plan and produce an explicit delta from current state to target. Combines the product model, current-state audit, and telemetry bes… | MIT |
| product-tracking-generate-implementation-guide | product-tracking-skills | Translate a tracking plan into an SDK-specific instrumentation guide. Shows how to make identify, group, and track calls using the target analytics SDK with real templat… | MIT |
| product-tracking-implement-tracking | product-tracking-skills | Generate real instrumentation code from the tracking plan and instrumentation guide. Produces typed SDK wrapper functions, identity management, and integration guidance.… | MIT |
| product-tracking-instrument-new-feature | product-tracking-skills | Update the tracking plan when a feature ships, changes, or is removed. Assesses whether new events are needed, extends existing events with properties where possible, an… | MIT |
| product-tracking-model-product | product-tracking-skills | Build a structured product model by scanning the codebase and talking to the user. Produces .telemetry/product.md — a description of what the product does, who uses it, … | MIT |
| memory-management | productivity | Two-tier memory system that makes Claude a true workplace collaborator. Decodes shorthand, acronyms, nicknames, and internal language so Claude understands requests like… | Apache |
| start | productivity | Initialize the productivity system and open the dashboard. Use when setting up the plugin for the first time, bootstrapping working memory from your existing task list, … | Apache |
| task-management | productivity | Simple task management using a shared TASKS.md file. Reference this when the user asks about their tasks, wants to add/complete tasks, or needs help tracking commitments. | Apache |
| update | productivity | Sync tasks and refresh memory from your current activity. Use when pulling new assignments from your project tracker into TASKS.md, triaging stale or overdue tasks, fill… | Apache |
| cold-start-interview | regulatory-legal | Cold-start interview — builds your watchlist, indexes the policy library, and learns your materiality threshold so the monitor surfaces signal instead of noise. Use on f… | – |
| comments | regulatory-legal | Review open NPRM comment periods, log decisions, track deadlines. Use when an NPRM has a comment window open and you need to surface deadlines, decide whether to file, o… | – |
| customize | regulatory-legal | > Guided customization of your regulatory practice profile — change one thing without re-running the whole cold-start interview. Adjust watched regulators, policy librar… | – |
| gap-surfacer | regulatory-legal | > Reference: shared gap- and comment-tracker framework backing /regulatory-legal:gaps and /regulatory-legal:comments. Tracks open policy gaps with remediation status, in… | – |
| gaps | regulatory-legal | Open gaps tracker — what's flagged and not yet closed. Use when the user asks "what gaps are open", "gap tracker", "remediation status", or wants to close (--close GAP-I… | – |
| matter-workspace | regulatory-legal | Manage matter workspaces — create, list, switch, close, or detach the active matter (practice-level). Use when working across multiple clients or matters and you need to… | – |
| policy-diff | regulatory-legal | Diff a specific regulatory change against the indexed policy library. Use when a reg has changed and you need to know which policies it touches and what the gap is, when… | – |
| policy-redraft | regulatory-legal | Produce a proposed marked-up policy redraft that closes a gap found by /regulatory-legal:gaps or /regulatory-legal:policy-diff. A first draft for internal review — not f… | – |
| reg-feed-watcher | regulatory-legal | Check regulatory feeds now and report what's new since the last check, filtered by your materiality threshold. Use when the user says "check the feeds", "what's new", "r… | – |
| account-context | sales | 360-degree view of an account - CRM data, recent email threads, docs, transcripts, and internal chat chatter, synthesized into one brief. Use when the user asks "tell me… | Apache |
| account-plan | sales | Build or refresh a strategic account plan - current state, goals, stakeholder coverage, opportunity map, risks, and the action plan - written to a doc and key fields syn… | Apache |
| account-research | sales | Research a target company and optionally a specific contact - company overview, recent news, likely priorities, and fit against your ICP. Cross-references existing CRM r… | Apache |
| account-tiering | sales | Score and tier a list of accounts (or your full book) against ICP fit and engagement signals to prioritize where to spend time. Use when the user asks to "tier my accoun… | Apache |
| call-prep | sales | Pre-call brief for an upcoming meeting - attendees, account history, prior call context from transcripts, open opportunity status, and suggested discovery questions. Use… | Apache |
| call-summary | sales | Turn a call transcript or call notes into a customer follow-up email draft, an internal chat summary, and proposed CRM updates. Use when the user says "call summary", "f… | Apache |
| close-plan | sales | Build the business case and mutual action plan for a deal - the why-buy/why-now story, the ROI framing, and the dated step-by-step path to signature shared with the cust… | Apache |
| competitive-intelligence | sales | Competitive analysis two ways - the in-deal play against a named competitor, and win/loss patterns, competitor mentions, and battlecards across the book. Use when the us… | Apache |
| create-an-asset | sales | Build a customer deck, one-pager or leave-behind from your account data, call notes and approved materials, with no made-up numbers. Use when the user asks for a sales a… | Apache |
| crm-hygiene-check | sales | Read-only audit of your CRM opportunities for missing fields, stale dates, and stage mismatches - outputs a fix checklist to apply by hand or through update-opportunity.… | Apache |
| customer-health | sales | Health check on a customer account and QBR-ready prep - relationship strength, engagement trend, risk signals, value delivered, and the agenda that makes the review wort… | Apache |
| customer-voice | sales | Surface what customers are actually saying - direct attributed quotes on a topic across call transcripts and email, across your accounts. Use when the user asks "what ar… | Apache |
| daily-briefing | sales | Morning rundown - today's meetings with account context, opps closing soon with stale flags, waiting customer emails, and the day's top actions. Use when the user says "… | Apache |
| deal-advance-gap | sales | Forward-looking gap check on one opportunity - exactly what is missing to advance it to the next stage and to close, with who does what by when. Use when the user asks "… | Apache |
| deal-review | sales | Deep-dive on a single opportunity - signal-adjusted health score, risks, gaps in qualification, and recommended next actions. Use when the user asks "review the [account… | Apache |
| deal-signals | sales | Proactive watch over your book - deals gone quiet, close dates slipping into view, champion changes, renewal windows opening, competitor mentions - surfaced as a short a… | Apache |
| deal-slip-scenario | sales | Model what happens to your number if a deal slips, shrinks, or dies - quota impact, coverage ratio change, and the substitute pipeline needed to stay on plan. Use when t… | Apache |
| draft-outreach | sales | Draft a personalized outreach email or multi-touch sequence to a prospect, create it as an email draft for review, and add the contact to a sequence in your sales engage… | Apache |
| end-of-day | sales | The closing beat of the day - every call processed or explicitly skipped, the CRM brought current, commitments captured, and tomorrow's top three teed up. Use when the u… | Apache |
| expansion-whitespace | sales | Find the expansion whitespace in an account or a book - what they own vs. what they could own, the evidence for each play, and the open opps to create. Use when the user… | Apache |
| forecast | sales | Generate the commit / best-case / pipeline narrative for a forecast call or a 1:1 with your manager - what's closing, what's at risk, what changed since last time. Use w… | Apache |
| handle-objection | sales | Work through a live objection or competitive threat - what's really being said, the response that has worked before, and the proof points to use, grounded in your own wi… | Apache |
| inbox-sweep | sales | Batch-process unread customer emails - classify, prioritize, and draft replies. Use when the user asks "sweep my inbox", "what customer emails need a reply", "draft repl… | Apache |
| lead-triage | sales | Score and route an inbound lead, or rank a backlog of leads, against your ICP and qualification framework, then recommend a priority and next action. Use when the user a… | Apache |
| log-activity | sales | Log a call, meeting, or email exchange to the CRM after the fact as a completed activity on the right account, opportunity, and contact - drafted from your description o… | Apache |
| pipeline-review | sales | Stage-by-stage pipeline health check - coverage, aging, conversion, and at-risk deals - from CRM opportunity data. Use when the user asks "review my pipeline", "pipeline… | Apache |
| renewal-radar | sales | Upcoming renewals with timing, risk, and uplift potential - and the renewal opportunity records to keep them honest. Use when the user asks "what renewals are coming up"… | Apache |
| rep-context | sales | Leader's prep on a single rep before a 1:1 - their pipeline, recent activity, what they've been working on per chat and calendar, and where they might need help. Use whe… | Apache |
| route-lead | sales | Decide who owns an unrouted lead or opportunity and manage the handoff - deterministic routing by the org's own rules, a routing card the human router accepts or overrid… | Apache |
| schedule-meeting | sales | Find a time, draft the invite, and book the meeting on Google Calendar or Outlook - then log it to the CRM as an event on the right account and opportunity. Use when the… | Apache |
| setup | sales | First-run setup - checks which tools are connected, shows what's connected and what each one unlocks, learns how you write from your sent email, and renders a starter da… | Apache |
| stakeholder-map | sales | Map the people in a deal or account - roles, influence, sentiment, who's missing, and your best access path to the people you haven't reached. Use when the user asks "wh… | Apache |
| team-pipeline | sales | Leader view - roll up a team's pipeline by rep and stage, flag at-risk deals, and surface coaching moments. Use when the user asks "show my team's pipeline", "team forec… | Apache |
| update-opportunity | sales | Guided updates to an opportunity - push the stage, move the close date, set next steps, fix amount or forecast category. Shows the before/after, writes what you ask for … | Apache |
| weekly-wrap | sales | End-of-week summary for a rep or leader - what closed, what moved, what slipped, and what's on deck Monday. Optionally drafts a chat post to the team channel. Use when t… | Apache |
| win-loss-review | sales | Analyze recently closed opportunities to find patterns in what wins and what loses - stage of loss, common objections from transcripts, deal characteristics. Leader-focu… | Apache |
| content-experimentation-best-practices | sanity-plugin | Content experimentation and A/B testing guidance covering experiment design, hypotheses, metrics, sample size, statistical foundations, CMS-managed variants, and common … | MIT |
| content-modeling-best-practices | sanity-plugin | Structured content modeling guidance for schema design, content architecture, content reuse, references versus embedded objects, separation of concerns, and taxonomies a… | MIT |
| portable-text-conversion | sanity-plugin | Convert HTML and Markdown content into Portable Text blocks for Sanity. Use when migrating content from legacy CMSs, importing HTML or Markdown into Sanity, building con… | MIT |
| portable-text-serialization | sanity-plugin | Render and serialize Portable Text to React, Svelte, Vue, Astro, HTML, Markdown, and plain text. Use when implementing Portable Text rendering in any frontend framework,… | MIT |
| sanity-best-practices | sanity-plugin | Sanity development best practices for schema design, GROQ queries, TypeGen, Visual Editing, images, Portable Text, Studio structure, localization, migrations, Sanity Fun… | MIT |
| sanity-migration | sanity-plugin | Plans, implements, and reviews migrations from other CMSes and content systems into Sanity. Use when migrating or replatforming to Sanity from AEM, Adobe Experience Mana… | MIT |
| sanity-studio-upgrade | sanity-plugin | Produces a tailored Sanity Studio upgrade plan by inspecting the repository's installed versions, config, and source, then reporting only the breaking changes that actua… | MIT |
| seo-aeo-best-practices | sanity-plugin | SEO and AEO best practices for metadata, Open Graph, sitemaps, robots.txt, hreflang, JSON-LD structured data, EEAT, and content optimized for search engines and AI answe… | MIT |
| ai-visibility | searchfit-seo | Analyze and improve how a brand appears in AI-generated responses (ChatGPT, Claude, Gemini, Perplexity). Use when the user asks about "AI visibility", "AI tracking", "ho… | MIT |
| broken-links | searchfit-seo | Find and fix broken links on a website or in a codebase. Use when the user asks to "check broken links", "find dead links", "fix 404s", "link checker", "broken link audi… | MIT |
| content-brief | searchfit-seo | Generate a detailed content brief for a specific article or page. Use when the user asks to "create a content brief", "write a brief", "article outline", "blog brief", "… | MIT |
| content-strategy | searchfit-seo | Develop a content strategy for SEO and organic growth. Use when the user asks to "plan content", "content strategy", "content calendar", "what should I write about", "co… | MIT |
| content-translation | searchfit-seo | Translate and localize website content for international SEO. Use when the user asks to "translate content", "localize my site", "multilingual SEO", "translate to [langu… | MIT |
| internal-linking | searchfit-seo | Analyze and improve internal linking strategy for a website. Use when the user asks about "internal links", "link structure", "site architecture", "link strategy", "orph… | MIT |
| keyword-clustering | searchfit-seo | Cluster and organize keywords into topical groups for SEO. Use when the user asks to "cluster keywords", "group keywords", "organize keywords", "keyword mapping", "topic… | MIT |
| on-page-seo | searchfit-seo | Optimize a specific page for on-page SEO. Use when the user asks to "optimize this page", "improve SEO for this page", "on-page optimization", "optimize meta tags", "imp… | MIT |
| schema-markup | searchfit-seo | Generate JSON-LD structured data / schema markup for web pages. Use when the user asks to "add schema", "generate JSON-LD", "structured data", "schema markup", "rich sni… | MIT |
| seo-audit | searchfit-seo | Run a comprehensive SEO audit on a website or codebase. Use when the user asks to "audit SEO", "check my site's SEO", "find SEO issues", "SEO health check", "technical S… | MIT |
| technical-seo | searchfit-seo | Perform a technical SEO audit on a website or codebase. Use when the user asks for "technical SEO", "site speed", "core web vitals", "crawlability", "indexation issues",… | MIT |
| slack-messaging | slack-by-salesforce | Guidance for composing well-formatted, effective Slack messages using mrkdwn syntax | MIT |
| slack-search | slack-by-salesforce | Guidance for effectively searching Slack to find messages, files, channels, and people | MIT |
| ad-manager | small-business | The ads consultant that becomes an ads agent. Reads paid-ad performance natively through the TikTok Ads connector, or via a build-connector Zapier connection for other a… | – |
| ap-processor | small-business | Works the bill pile end to end: reads bills and vendor statements out of the AP inbox or from uploaded PDFs and phone photos, pulls out vendor, amount, due date, and lin… | – |
| brand-style | small-business | Sets and updates the owner's brand look and output preferences, which every page and document the plugin produces then follows automatically. Captures the brand from a p… | – |
| build-agent | small-business | Turns a task the owner keeps doing by hand into a named, reusable skill they can trigger by name or put on a schedule. Watches them do it once or listens to them describ… | – |
| build-connector | small-business | Gets Claude talking to a tool nobody built an official connector for. Works out what the system is, checks the Claude connector directory for an existing connector first… | – |
| business-pulse | small-business | Produces a one-page cross-functional business snapshot for SMB owners — cash position (the ledger: MYOB, NetSuite, QuickBooks, Xero, or Zoho Books), sales trend (PayPal/… | – |
| call-list | small-business | Builds today's call list. Runs lead-triage to rank the top-5 leads most worth calling, supplies talking points from email history, blocks time on the calendar, and draft… | – |
| canva-creator | small-business | Takes an approved content brief and executes a campaign end-to-end: builds the posting calendar, generates Canva designs for social posts, drafts caption and email copy,… | – |
| cash-flow-snapshot | small-business | Reads AR/AP, historical cash timing, and known fixed costs from the ledger (MYOB, NetSuite, QuickBooks, Xero, or Zoho Books) or from PayPal, Square, or Stripe — or a CSV… | – |
| close-month | small-business | Closes the books and turns them into a decision as a three-link chain — month-end-prep reconciles the ledger against every connected payment processor and writes the P&L… | – |
| content-strategy | small-business | Analyzes sales data from PayPal and QuickBooks to find top performers and slow movers, layers in seasonality, and produces a prioritized 30-day content brief: what to pu… | – |
| contract-review | small-business | Lightweight NDA, MSA, and vendor contract review for SMBs without legal on staff. Reads contracts from local files, mail attachments (Gmail or M365), a connected file st… | – |
| crm-autopilot | small-business | Keeps the CRM current without the owner ever opening it. Creates and updates contacts and deals from email, calendar, and call transcripts; logs activity automatically; … | – |
| grant-rfp-writer | small-business | Finds grant and solicitation opportunities the organization actually qualifies for, runs a hard go/no-go before anyone starts writing, drafts the application or response… | – |
| grow-pipeline | small-business | Fills the funnel end to end without the owner babysitting it — reads the market and the competition for context, builds a ranked list of named prospects with a reason at… | – |
| growth-pulse | small-business | Answers one question for an SMB owner — is the growth engine actually working? Pulls sales trend by channel, funnel conversion, campaign return, best and worst performin… | – |
| hiring-screener | small-business | Takes a pile of applications and turns it into a ranked shortlist, scored only against the job's stated rubric, with drafted replies to every candidate, scheduled interv… | – |
| inbox-manager | small-business | Turns a full inbox into a short, ranked list of what actually needs the owner. Reads the mail, sorts it into needs-you, drafted-and-waiting, and handled, writes replies … | – |
| inventory-planner | small-business | Works out what to reorder and when, from what is actually selling: pulls sales history and stock on hand from Shopify, Square, NetSuite, or an uploaded CSV, computes 7-d… | – |
| invoice-chase | small-business | Drafts overdue-invoice reminder emails from the ledger (MYOB, NetSuite, QuickBooks, Xero, or Zoho Books) plus PayPal, Stripe, and Airwallex data, matched to each custome… | – |
| job-post-builder | small-business | Builds end-to-end hiring packets — job post, structured interview guide with scoring rubric, and offer letter template — from a hiring brief. Triggers on: \"help me hire… | – |
| lead-finder | small-business | Builds a ranked list of prospects worth contacting. Works out the owner's ideal customer profile from the customers they already have, finds look-alike companies and the… | – |
| lead-triage | small-business | Scores inbound HubSpot leads by engagement signals, company fit, and urgency markers, ranks the ones worth a call today with talking points, drafts the follow-ups, and p… | – |
| marketing-monday | small-business | Delivers the weekly growth briefing as one merged read — whether the growth engine is working, what customers are saying in public and private, what competitors actually… | – |
| monday-brief | small-business | Runs the owner's Monday morning briefing as a two-link chain — business-pulse for the cross-connector snapshot of cash, sales, and pipeline, and report-builder for any s… | – |
| month-end-prep | small-business | Reconciles the accounting ledger (MYOB, NetSuite, QuickBooks, Xero, or Zoho Books) against PayPal, Shopify, Square, and Stripe settlements, flags transactions that need … | – |
| outreach-composer | small-business | Writes prospect outreach and follow-up sequences that sound like the owner wrote them, not like an AI did. Learns a voice profile from the owner's own sent mail, grounds… | – |
| pay-the-bills | small-business | Works the bill pile from the AP inbox all the way to a staged payment run — reads and codes every bill, then checks the cash position before a dollar is committed, then … | – |
| payroll-prep | small-business | Gets payroll ready to run without anyone getting shorted: pulls timesheets from Gusto, QuickBooks Payroll, or an uploaded spreadsheet, totals regular, overtime, and PTO … | – |
| plan-payroll | small-business | Runs the payroll-confidence chain end to end — forecasts cash across the payroll window with cash-flow-snapshot, ranks and drafts overdue-invoice reminders with invoice-… | – |
| proposal-builder | small-business | Turns whatever came out of a discovery conversation — a call transcript, a voice memo, jobsite photos, an RFP document, a set of drawings, or scrappy notes — into a bran… | – |
| reactivate | small-business | Wins back customers who have quietly stopped buying — finds the ones whose gap has stretched past their own normal rhythm or who are showing churn signals, ranks them by… | – |
| report-builder | small-business | Turns a plain-English description of a recurring report into a real, repeatable report — defines the metrics, pulls them from whatever data sources are connected, delive… | – |
| report-pack | small-business | Delivers the owner's custom recurring report pack on a set cadence — runs the saved report definition from report-builder, wraps it in a business-pulse snapshot so the n… | – |
| restock | small-business | Turns what is actually selling into a reorder decision and gets it all the way into the books — computes sales velocity and conservative stockout dates per item, sizes t… | – |
| review-reputation | small-business | Watches what customers are saying in public and in private, then does something about it. Aggregates Google, Yelp, and Facebook reviews alongside disputes, tickets, and … | – |
| seo-ai-visibility | small-business | Audits and fixes both halves of being found — classic search and AI answers. Search side: rankings, site structure, page speed, titles and descriptions, and content that… | – |
| smb-onboard | small-business | Claude as the trainer. Walks an SMB owner through connecting their first two tools, runs one recipe to prove immediate value, interviews them about their business (indus… | – |
| smb-router | small-business | The front door to the Small Business plugin. Listens to what the owner needs right now — vague or specific — and routes them to the best skill or slash command for the m… | – |
| social-content-engine | small-business | Runs the owner's content operation as a standing thing rather than a one-off: keeps a rolling posting calendar, learns the owner's voice, generates on-brand Canva graphi… | – |
| speed-to-lead | small-business | Makes sure no inbound lead goes unanswered. Watches web forms, the shared inbox, and the CRM for new inquiries, qualifies each one against the owner's criteria, drafts a… | – |
| tax-prep | small-business | Prepares tax materials as a two-link chain — month-end-prep confirms the books are closed and reconciled first, then tax-season-organizer calculates the quarterly estima… | – |
| tax-season-organizer | small-business | Prepares tax-season materials for the owner's accountant, not tax advice. US federal tax; a non-US business gets its closed-books packet instead. Two modes: (1) quarterl… | – |
| ticket-deflector | small-business | Reads a forwarded customer email or ticket, pulls order and refund status from a payments connector (PayPal, Square, or Stripe) or Shopify, account history from the CRM,… | – |
| earnings-preview-single | sp-global | Generate a concise 4-5 page equity research earnings preview for a single company. Analyzes the most recent earnings transcript, competitor landscape, valuation, and rec… | – |
| funding-digest | sp-global | Generate a polished one-page PowerPoint slide summarizing key takeaways from recent funding rounds and notable capital markets activity across a user's watched sectors o… | – |
| tear-sheet | sp-global | Generate professional company tear sheets using S&P Capital IQ data via the Kensho LLM-ready API MCP server. Use this skill whenever the user asks for a tear sheet, comp… | – |
| build-zoom-bot | zoom-plugin | Build a Zoom meeting bot, recorder, or real-time media workflow. Use when joining meetings programmatically, processing live media or transcripts, or combining Meeting S… | MIT |
| build-zoom-contact-center-app | zoom-plugin | Reference skill for Zoom Contact Center. Use after routing to a contact-center workflow when implementing app, web, or native integrations; engagement context and state … | MIT |
| build-zoom-meeting-app | zoom-plugin | Build or embed a Zoom meeting flow. Use when implementing Meeting SDK joins, web or mobile meeting embeds, meeting lifecycle flows, or when deciding between Meeting SDK … | MIT |
| build-zoom-meeting-sdk-app | zoom-plugin | Reference skill for Zoom Meeting SDK. Use after routing to a meeting-embed workflow when implementing real Zoom meeting joins, platform-specific SDK behavior, auth and j… | MIT |
| build-zoom-phone-integration | zoom-plugin | Reference skill for Zoom Phone. Use after routing to a phone workflow when implementing OAuth, Phone APIs, webhooks, Smart Embed events, URI schemes, CRM or CTI dialers,… | MIT |
| build-zoom-rest-api-app | zoom-plugin | Reference skill for Zoom REST API. Use after choosing an API-based workflow when you need endpoint selection, resource-management patterns, OAuth requirements, rate-limi… | MIT |
| build-zoom-team-chat-app | zoom-plugin | Reference skill for Zoom Team Chat. Use after routing to a chat workflow when building user-scoped messaging integrations, chatbot experiences, rich cards, buttons, slas… | MIT |
| build-zoom-video-sdk-app | zoom-plugin | Reference skill for Zoom Video SDK. Use after routing to a custom-session workflow when the user needs full control over the video experience rather than an actual Zoom … | MIT |
| build-zoom-virtual-agent | zoom-plugin | Reference skill for Zoom Virtual Agent. Use after routing to a virtual-agent workflow when implementing web embeds, Android or iOS wrapper integrations, knowledge-base s… | MIT |
| choose-zoom-approach | zoom-plugin | Choose the right Zoom architecture for a use case. Use when deciding between REST API, Webhooks, WebSockets, Meeting SDK, Video SDK, Zoom Apps SDK, Zoom MCP, Phone, Cont… | MIT |
| debug-zoom | zoom-plugin | Debug a broken Zoom integration by isolating the failure point and routing into the right Zoom references. Use when auth, API, webhook, SDK, or MCP behavior is failing a… | MIT |
| debug-zoom-integration | zoom-plugin | Debug broken Zoom implementations quickly. Use when auth, webhooks, SDK joins, MCP transport, or real-time media workflows are failing and you need to isolate the layer … | MIT |
| design-mcp-workflow | zoom-plugin | Design a Zoom MCP workflow for Claude. Use when deciding whether Zoom MCP fits a task, when planning tool-based AI workflows, or when separating MCP responsibilities fro… | MIT |
| plan-zoom-integration | zoom-plugin | Turn a Zoom integration idea into an implementation plan with architecture, auth, and delivery milestones. Use when you need a practical build plan, phased delivery sequ… | MIT |
| plan-zoom-product | zoom-plugin | Choose the right Zoom building surface for a use case and explain the tradeoffs clearly. Use when deciding between REST API, Webhooks, WebSockets, Meeting SDK, Video SDK… | MIT |
| probe-sdk | zoom-plugin | Reference skill for Zoom Probe SDK. Use after routing to a preflight workflow when testing browser compatibility, media permissions, audio or video diagnostics, and netw… | MIT |
| rivet-sdk | zoom-plugin | Reference skill for Zoom Rivet SDK. Use after routing to a Rivet-based server workflow when implementing auth handling, webhook consumers, API wrappers, multi-module com… | MIT |
| scribe | zoom-plugin | Reference skill for Zoom AI Services Scribe. Use after routing to a transcription workflow when handling uploaded or stored media, Build-platform JWT auth, fast mode tra… | MIT |
| setup-zoom-mcp | zoom-plugin | Decide when Zoom MCP is the right fit and produce a safe setup plan for Claude. Use when planning AI workflows over Zoom data, deciding between MCP and REST, or defining… | MIT |
| setup-zoom-oauth | zoom-plugin | Implement Zoom authentication correctly. Use when setting up app credentials, choosing an OAuth grant, requesting scopes, handling token refresh, or debugging auth failu… | MIT |
| setup-zoom-webhooks | zoom-plugin | Reference skill for Zoom webhooks. Use after routing to an event-driven workflow when implementing subscriptions, signature verification, delivery handling, retries, or … | MIT |
| setup-zoom-websockets | zoom-plugin | Reference skill for Zoom WebSockets. Use after routing to a low-latency event workflow when persistent connections, faster event delivery, or security constraints make W… | MIT |
| start | zoom-plugin | Start here for any Zoom integration or app idea. Use when you need to choose the right Zoom surface, shape the architecture, or route into the correct implementation ski… | MIT |
| ui-toolkit/web | zoom-plugin | Reference skill for Zoom Video SDK UI Toolkit. Use after routing to a web video workflow when you want prebuilt React UI instead of building a fully custom Video SDK int… | MIT |
| zoom-apps-sdk | zoom-plugin | Reference skill for Zoom Apps SDK. Use after routing to an in-client app workflow when building web apps that run inside Zoom meetings, webinars, the main client, or Zoo… | MIT |
| zoom-cobrowse-sdk | zoom-plugin | Reference skill for Zoom Cobrowse SDK. Use after routing to a collaborative-support workflow when implementing browser co-browsing, annotation tools, privacy masking, re… | MIT |
| zoom-general | zoom-plugin | Cross-product Zoom reference skill. Use after the workflow is clear when you need shared platform guidance, app-model comparisons, authentication context, scopes, market… | MIT |
| zoom-mcp | zoom-plugin | Guidance for the bundled Zoom MCP connectors. Use after routing to an MCP workflow when planning or troubleshooting tool-based access to meetings, recordings, meeting as… | MIT |
| zoom-oauth | zoom-plugin | Reference skill for Zoom authentication. Use after routing to an auth workflow when choosing app credentials, grant types, scopes, token refresh behavior, or debugging Z… | MIT |
| zoom-rtms | zoom-plugin | Reference skill for Zoom RTMS. Use after routing to a live-media workflow when processing real-time audio, video, chat, transcripts, screen share, or contact-center voic… | MIT |
| account-health | zoominfo | Assess the health of an account from its recent conversations — sentiment trajectory and risk signals — backed by an engagement timeline and an account_research snapshot… | MIT |
| account-relationship-recap | zoominfo | Recap where things stand with a company across recent conversations, with emphasis on how the relationship is evolving. Identify the account by ZoomInfo company ID (pref… | MIT |
| account-research | zoominfo | Produce a full intelligence brief on a target company — firmographics, CRM/account context, intent signals, recent news, scoops, and competitive landscape — framed by yo… | MIT |
| ae-cs-handoff | zoominfo | Produce an AE-to-CS handoff brief — everything the incoming CSM needs from the sales conversations. Builds an engagement timeline, then runs conversation_intelligence in… | MIT |
| build-list | zoominfo | Build a list of contacts or companies matching specific criteria. Describe what you're looking for in natural language and get a structured, tabular list you can export.… | MIT |
| buying-committee | zoominfo | Map the buying committee at a target account. Identifies decision-makers, prioritizes who to engage, and surfaces gaps and multi-thread risks. Leads with a TL;DR (top 3 … | MIT |
| call-coaching | zoominfo | Coach a rep on how they handled a specific call — discovery quality, objection handling, talk dynamics, and next-call focus. Name the call if you know it, or let the ski… | MIT |
| call-recap | zoominfo | Recap a recent call with a tight summary, the decisions made, action items, and open questions. Name the call (account and/or date) if you know it, or let the skill pull… | MIT |
| commitment-ledger | zoominfo | Build a ledger of what we promised versus what they promised, and what is still outstanding, across the last few engagements with an account or contact. Uses conversatio… | MIT |
| company-intent-monitor | zoominfo | Monitor a company's buyer-intent signals and assess fit against your GTM context. Uses company signals scoped to intent for a single account, returns the recent topics i… | MIT |
| company-news-monitor | zoominfo | Monitor recent news and business events for a company and deliver a quick digest. Uses company signals scoped to news and scoops for a single account, grouped by type an… | MIT |
| competitor-analysis | zoominfo | Produce a fact-led competitive intel brief on one or more competitors — firmographics, recent strategic moves, product positioning, ICP overlap, and discovery questions.… | MIT |
| contact-relationship-recap | zoominfo | Recap where things stand with a specific person across recent conversations, with emphasis on how the relationship is evolving. Identify the contact by ZoomInfo contact … | MIT |
| daily-brief | zoominfo | Brief the user on their day. Pull today's (or a named day's) meetings and, for each, synthesize the current state of play, a suggested focus or objective, and any follow… | MIT |
| decision-process-mapper | zoominfo | Map a prospect's buying process as voiced on recent calls — their stated decision criteria, timeline, steps, and approvers. Uses conversation_intelligence over an accoun… | MIT |
| draft-follow-up | zoominfo | Draft a follow-up email after a call by extracting the commitments and next steps that were actually agreed, then writing a compact, friendly-professional message. Name … | MIT |
| email-thread-summarizer | zoominfo | Summarize a long email thread into its current state, the decisions and key points, and the open questions. Finds the thread with browse_engagements (emails), then uses … | MIT |
| engagement-timeline | zoominfo | Build a timeline of engagements (meetings and emails) with an account or contact over a date range. Identify the account or contact by ZoomInfo ID (preferred), or by nam… | MIT |
| enrich-company | zoominfo | Look up a company's full profile. Provide a company name, domain, ticker symbol, or ZoomInfo company ID. Returns firmographics, financials, corporate structure, growth s… | MIT |
| enrich-contact | zoominfo | Look up a person's full professional profile. Provide a name and company, email address, phone number, or ZoomInfo person ID. Returns title, department, contact details,… | MIT |
| exec-brief | zoominfo | Produce a succinct one-pager for an executive dropping into a call with zero context. Blends account_research (who they are, deal state), conversation_intelligence (what… | MIT |
| find-similar | zoominfo | Find companies or contacts similar to a given reference. Provide a company name/domain or a person's name/email and get a ranked list of lookalikes scored by similarity.… | MIT |
| meeting-prep | zoominfo | Prepare for an upcoming meeting with a company. Identify the account by ZoomInfo account/company ID (preferred) or by company name, domain, or ticker (which triggers a l… | MIT |
| mutual-action-plan | zoominfo | Build a mutual action plan (MAP) from what was actually discussed on recent calls — the shared, dated set of steps each side owns to reach the goal. Reviews recent engag… | MIT |
| next-best-action | zoominfo | Recommend the next best action on a deal or relationship, grounded in the current conversation state. Uses conversation_intelligence as the primary source, with account_… | MIT |
| objection-blocker-tracker | zoominfo | Track the open objections and blockers on a deal and how they have evolved across recent calls. Uses conversation_intelligence over an account's or contact's recent enga… | MIT |
| personalize-email | zoominfo | Generate 1-3 personalized email variants for a single prospect. The composition bar adapts to the use case — cold_outbound demands a signal → pain → positioning chain; f… | MIT |
| qbr-prep | zoominfo | Assemble a QBR prep pack for a business review — value moments, usage and adoption themes, risks, and open items, with a deal and relationship snapshot. Combines account… | MIT |
| recommend-contacts | zoominfo | Get AI-powered contact recommendations at a target company based on your ZoomInfo interaction history. Provide a company name or domain and optionally a use case. | MIT |
| renewal-prep | zoominfo | Prepare for a renewal by assembling pre-renewal context — value delivered and value moments, risk handles, and stakeholder state — from recent conversations and account_… | MIT |
| score-accounts | zoominfo | Score and rank a list of accounts (mixed ZoomInfo company IDs, names, or domains) by ICP fit + buying intent + recent triggers. Returns per-account composite score (0–10… | MIT |
| score-leads | zoominfo | Score and prioritize leads or cold contacts (mixed ZoomInfo person IDs, emails, or name+company rows). Returns Hot / Warm / Cold tier per lead with a response-time SLA t… | MIT |
| tam-sizer | zoominfo | Size the total addressable market (TAM) for an Ideal Customer Profile (ICP) using ZoomInfo's verified company database. Iteratively refine the firmographic and technogra… | MIT |
| tech-stack-snapshot | zoominfo | Produce a technology-stack snapshot for one or more companies — what CRM, marketing automation, sales engagement, data warehouse, analytics, conversation intelligence, a… | MIT |
| why-now | zoominfo | Build a "why now" case for reaching out to a company — the timing thesis and the specific hooks to lead with — by combining company signals (intent, news, scoops), accou… | MIT |

## Plugin (claude.ai synchronisiert) – Agents (25)

| الاسم | المصدر | شو بتعمل | الترخيص |
|---|---|---|---|
| performance-marketing-agent | adspirer-ads-agent | Brand-specific performance marketing agent. Connects to Adspirer MCP for live\nad platform data, bootstraps brand workspaces, and manages campaigns across\nGoogle Ads, M… | MIT |
| content-generation | brand-voice | Generates brand-aligned sales and marketing content by applying brand guidelines to specific content requests. Use this agent for long-form content, batch generation, or… | MIT |
| conversation-analysis | brand-voice | Analyzes sales call transcripts to extract brand voice patterns, messaging effectiveness, and tone variations. Use this agent when processing multiple transcripts or per… | MIT |
| discover-brand | brand-voice | Autonomously searches enterprise platforms to discover brand-related documents, transcripts, and design assets. Use when the user wants to build brand guidelines but doe… | MIT |
| document-analysis | brand-voice | Analyzes brand documents to extract voice attributes, messaging, terminology, and examples. Use this agent when processing multiple brand documents or performing cross-d… | MIT |
| quality-assurance | brand-voice | Validates content and brand guidelines against brand standards. Use this agent to check compliance, consistency, completeness, and open question coverage before finalizi… | MIT |
| cavecrew-builder | caveman | > Surgical 1-2 file edit. Typo fixes, single-function rewrites, mechanical renames, comment removal, format-preserving tweaks. Hard refuses 3+ file scope. Returns cavema… | MIT |
| cavecrew-investigator | caveman | > Read-only code locator. Returns file:line table for "where is X defined", "what calls Y", "list all uses of Z", "map this directory". Output is caveman-compressed so t… | MIT |
| cavecrew-reviewer | caveman | > Diff/branch/file reviewer. One line per finding, severity-tagged, no praise, no scope creep. Output format `path:line: <emoji> <severity>: <problem>. <fix>.` Use for "… | MIT |
| cockroachdb-dba | cockroachdb | CockroachDB database administration agent. Use when diagnosing performance issues, reviewing schema designs, analyzing query plans, troubleshooting cluster problems, or … | Apache |
| cockroachdb-developer | cockroachdb | CockroachDB application developer agent. Use when building applications on CockroachDB, configuring ORMs/drivers, implementing transaction retry logic, optimizing querie… | Apache |
| cockroachdb-operator | cockroachdb | CockroachDB operator and SRE agent. Use when managing cluster operations, monitoring, alerting, incident response, backup/restore, scaling, version upgrades, node mainte… | Apache |
| deal-debrief | commercial-legal | > Weekly agent that surfaces recently signed agreements containing playbook deviations and prompts the attorney to log context while memory is fresh. Runs weekly by defa… | – |
| playbook-monitor | commercial-legal | > Data-triggered agent that watches the deviation log and proposes playbook updates when a clause position has been deviated from enough times to suggest the playbook is… | – |
| renewal-watcher | commercial-legal | > Scheduled agent that checks the renewal register and posts what's coming up. Runs weekly by default. Posts to the channel named in `~/.claude/plugins/config/claude-for… | – |
| dataroom-watcher | corporate-legal | > Monitors the VDR for new document uploads and posts closing checklist status on schedule. Flags new uploads that match high-priority categories. Trigger: "what's new i… | – |
| leave-tracker | employment-legal | > Weekly agent that monitors open employee leaves with hard legal deadlines — FMLA, state equivalents (e.g., CA CFRA, NY PFL), USERRA, ADA leave as accommodation — and f… | – |
| ip-renewal-watcher | ip-legal | > Scheduled agent that reads the IP portfolio register, computes what's due, and posts a ranked deadline report. Runs weekly by default. Posts to the channel named in `~… | – |
| registry-sync | legal-builder-hub | > Periodic check of watched registries for new and updated skills. Posts notifications per update preferences. Trigger: "sync registries", "anything new", or on schedule. | – |
| docket-watcher | litigation-legal | > Scheduled agent that watches court dockets for matters in the active portfolio. Pulls new filings, computes candidate deadlines, cross-references against each matter's… | – |
| nimble-analyst | nimble | Deep analysis agent for Nimble business skills. Use when a skill needs to\nsynthesize research findings, cross-reference data, produce structured reports,\nor make strat… | MIT |
| nimble-researcher | nimble | Fast data gathering agent for Nimble business skills. Use proactively when a\nskill needs to search the web, find news, or gather raw data about companies,\ncompetitors,… | MIT |
| launch-watcher | product-legal | > Monitors the launch tracker (Jira/Linear) for upcoming launches that likely need legal review, flags them before product counsel gets surprised. Runs daily. Trigger: "… | – |
| tracking-watchdog | product-tracking-skills | Proactive tracking coverage monitor. Use automatically after code changes that add new features, modify existing functionality, or change user-facing behavior. Checks wh… | MIT |
| reg-change-monitor | regulatory-legal | > Scheduled agent that checks regulatory feeds and posts a filtered digest. Runs per the cadence in ~/.claude/plugins/config/claude-for-legal/regulatory-legal/CLAUDE.md.… | – |

## Plugin (claude.ai synchronisiert) – Befehle (/…) (54)

| الاسم | المصدر | شو بتعمل | الترخيص |
|---|---|---|---|
| performance-review | adspirer-ads-agent | Run a cross-platform performance review for this brand | MIT |
| refresh-brand-context | adspirer-ads-agent | Re-scan brand docs and update CLAUDE.md with latest info | MIT |
| setup | adspirer-ads-agent | Set up your brand workspace — connect to Adspirer and pull campaign data | MIT |
| wasted-spend | adspirer-ads-agent | Find and fix wasted ad spend across all platforms | MIT |
| write-ad-copy | adspirer-ads-agent | Write brand-voice-compliant ad copy for a specific platform | MIT |
| discover-brand | brand-voice | Search connected platforms for brand materials and produce a discovery report | MIT |
| enforce-voice | brand-voice | Apply brand guidelines to content creation | MIT |
| generate-guidelines | brand-voice | Generate brand voice guidelines from documents, transcripts, discovery reports, or any combination | MIT |
| caveman | caveman | Switch caveman intensity level (lite/full/ultra/wenyan) | MIT |
| caveman-commit | caveman | Generate terse caveman-style commit message | MIT |
| caveman-compress | caveman | Compress a markdown/text file into caveman format to save tokens | MIT |
| caveman-help | caveman | Quick reference card for caveman modes, slash commands, and triggers | MIT |
| caveman-init | caveman | Drop the always-on caveman activation rule into the current repo for every IDE agent | MIT |
| caveman-review | caveman | One-line code review comments | MIT |
| caveman-stats | caveman | Real session token usage + lifetime savings + USD. Tweetable line via --share. | MIT |
| access-policies | claude-for-msft-365-install | Build the access_policies value — the granular, IAM-shaped way to allow or deny add-in features | – |
| bootstrap | claude-for-msft-365-install | Build the bootstrap endpoint — per-user MCP servers, skills, dynamic config | – |
| consent | claude-for-msft-365-install | Azure admin consent URLs — one-time tenant approval for Entra SSO and Outlook Graph access | – |
| debug | claude-for-msft-365-install | Diagnose deployment issues (stale config, connect failures, missing add-in) | – |
| entra-app | claude-for-msft-365-install |  | – |
| export-data | claude-for-msft-365-install | Export a copy of a user's add-in chat history, skills, MCP registrations, and settings before a machine is rebuilt | – |
| manifest | claude-for-msft-365-install | Generate the add-in manifest XML with your cloud config baked in | – |
| setup | claude-for-msft-365-install | Setup wizard — provision Vertex/Bedrock/Foundry/gateway, admin consent, generate manifest(s) | – |
| update-user-attrs | claude-for-msft-365-install | Set per-user config (tokens, region overrides) via Azure AD extension attributes | – |
| generate-account-plan | common-room | Generate a comprehensive strategic account plan | Apache |
| weekly-brief | common-room | Generate a weekly prep briefing from your calendar and Common Room | Apache |
| buyer-list | investment-banking | Build a buyer universe for a sell-side process | – |
| cim | investment-banking | Draft a Confidential Information Memorandum | – |
| deal-tracker | investment-banking | Track and review live deal pipeline | – |
| merger-model | investment-banking | Build an accretion/dilution merger model | – |
| one-pager | investment-banking | Create a one-page company strip profile using branded PPT template | – |
| process-letter | investment-banking | Draft a process letter or bid instructions | – |
| teaser | investment-banking | Draft an anonymous one-page teaser | – |
| search | nimble | Web search (default for all search and research queries) | MIT |
| annotate | pdf-viewer | Collaboratively annotate a PDF — propose markup, review together, iterate | Apache |
| fill-form | pdf-viewer | Fill PDF form fields interactively with live visual feedback | Apache |
| open | pdf-viewer | Open a PDF in the interactive viewer | Apache |
| sign | pdf-viewer | Place a signature or initials image on a PDF | Apache |
| brainstorm | product-management | Brainstorm a product idea, problem space, or strategic question with a sharp thinking partner | Apache |
| deploy-schema | sanity-plugin | Deploy Sanity schema to the Content Lake with verification. | MIT |
| sanity | sanity-plugin | Lists available Sanity skills and help topics. | MIT |
| sanity-review | sanity-plugin | Review code for Sanity best practices and common issues. | MIT |
| typegen | sanity-plugin | Run Sanity TypeGen and troubleshoot type generation issues. | MIT |
| create-content | searchfit-seo | Generate SEO-optimized content for a specific topic or keyword. Creates a full article with title, meta description, headings, body, internal links, and schema markup. | MIT |
| create-topic | searchfit-seo | Research and generate a complete topic plan with keyword mapping, content angle, audience targeting, and competitive positioning. Use before writing content to ensure yo… | MIT |
| generate-schema | searchfit-seo | Generate JSON-LD structured data / schema markup for a page. Outputs ready-to-paste schema based on the page content. | MIT |
| keyword-cluster | searchfit-seo | Cluster a list of keywords into topical groups mapped to content pages. Paste or provide keywords and get organized clusters with content recommendations. | MIT |
| seo-check | searchfit-seo | Quick SEO check on the current file or page. Instantly evaluates title, meta, headings, images, and structured data for SEO best practices. | MIT |
| translate-content | searchfit-seo | Translate and localize content for international SEO. Translates with keyword research, hreflang tags, and cultural adaptation — not just word-for-word translation. | MIT |
| channel-digest | slack-by-salesforce | Get a digest of recent activity across multiple Slack channels | MIT |
| draft-announcement | slack-by-salesforce | Draft a well-formatted Slack announcement and save it as a draft | MIT |
| find-discussions | slack-by-salesforce | Find discussions about a specific topic across Slack channels | MIT |
| standup | slack-by-salesforce | Generate a standup update based on your recent Slack activity | MIT |
| summarize-channel | slack-by-salesforce | Summarize recent activity in a Slack channel | MIT |

## Plugin (claude.ai synchronisiert) – MCP-Server (Verbindungen) (247)

| الاسم | المصدر | شو بتعمل | الترخيص |
|---|---|---|---|
| Adobe | adobe-for-creativity | https://adobe-creativity.adobe.io/mcp | Apache-2.0 |
| adspirer | adspirer-ads-agent | https://mcp.adspirer.com/mcp | MIT |
| Google Drive | ai-governance-legal | https://drivemcp.googleapis.com/mcp/v1 | – |
| Slack | ai-governance-legal | https://mcp.slack.com/mcp | – |
| apollo | apollo | https://mcp.apollo.io/mcp | MIT |
| atlan | atlan | https://mcp.atlan.com/mcp | MIT |
| benchling | bio-research |  | Apache |
| biorender | bio-research | https://mcp.services.biorender.com/mcp | Apache |
| biorxiv | bio-research | https://hcls.mcp.claude.com/biorxiv/mcp | Apache |
| c-trials | bio-research | https://hcls.mcp.claude.com/clinical_trials/mcp | Apache |
| chembl | bio-research | https://hcls.mcp.claude.com/chembl/mcp | Apache |
| consensus | bio-research | https://mcp.consensus.app/mcp | Apache |
| ot | bio-research | https://mcp.platform.opentargets.org/mcp | Apache |
| owkin | bio-research | https://mcp.k.owkin.com/mcp | Apache |
| pubmed | bio-research | https://pubmed.mcp.claude.com/mcp | Apache |
| synapse | bio-research | https://mcp.synapse.org/mcp | Apache |
| wiley | bio-research | https://connector.scholargateway.ai/mcp | Apache |
| atlassian | brand-voice | https://mcp.atlassian.com/v1/mcp | MIT |
| box | brand-voice | https://mcp.box.com | MIT |
| figma | brand-voice | https://mcp.figma.com/mcp | MIT |
| gong | brand-voice | https://mcp.gong.io/mcp | MIT |
| granola | brand-voice | https://mcp.granola.ai/mcp | MIT |
| notion | brand-voice | https://mcp.notion.com/mcp | MIT |
| canva | canva | https://mcp.canva.com/mcp | – |
| cockroachdb-cloud | cockroachdb | https://cockroachlabs.cloud/mcp | Apache |
| cockroachdb-toolbox | cockroachdb | toolbox --config ${CLAUDE_PLUGIN_ROOT}/tools.yaml --stdio | Apache |
| cockroachdb-toolbox-http | cockroachdb | http://127.0.0.1:5000/mcp | Apache |
| Definely | commercial-legal | https://mcp.uk.definely.com/api/proxy/core-mcp | – |
| DocuSign | commercial-legal | https://mcp.docusign.com/mcp | – |
| Google Drive | commercial-legal | https://drivemcp.googleapis.com/mcp/v1 | – |
| Ironclad | commercial-legal | https://mcp.na1.ironcladapp.com/mcp | – |
| Slack | commercial-legal | https://mcp.slack.com/mcp | – |
| TopCounsel | commercial-legal | https://api.techgc.co/api/mcp/topcounsel | – |
| iManage | commercial-legal | https://cloudimanage.com/mcp/work | – |
| common-room | common-room | https://mcp.commonroom.io/mcp | Apache |
| Box | corporate-legal | https://mcp.box.com/mcp | – |
| Definely | corporate-legal | https://mcp.uk.definely.com/api/proxy/core-mcp | – |
| Google Drive | corporate-legal | https://drivemcp.googleapis.com/mcp/v1 | – |
| Slack | corporate-legal | https://mcp.slack.com/mcp | – |
| Solve Intelligence | corporate-legal | https://api.solveintelligence.com/mcp/ | – |
| TopCounsel | corporate-legal | https://api.techgc.co/api/mcp/topcounsel | – |
| iManage | corporate-legal | https://cloudimanage.com/mcp/work | – |
| atlassian | customer-support | https://mcp.atlassian.com/v1/mcp | Apache |
| gmail | customer-support |  | Apache |
| google calendar | customer-support |  | Apache |
| guru | customer-support | https://mcp.api.getguru.com/mcp | Apache |
| hubspot | customer-support | https://mcp.hubspot.com/anthropic | Apache |
| intercom | customer-support | https://mcp.intercom.com/mcp | Apache |
| notion | customer-support | https://mcp.notion.com/mcp | Apache |
| slack | customer-support | https://mcp.slack.com/mcp | Apache |
| daloopa | daloopa | https://mcp.daloopa.com/server/mcp | Apache |
| daloopa-docs | daloopa | https://docs.daloopa.com/mcp | Apache |
| amplitude | data | https://mcp.amplitude.com/mcp | Apache |
| amplitude-eu | data | https://mcp.eu.amplitude.com/mcp | Apache |
| atlassian | data | https://mcp.atlassian.com/v1/mcp | Apache |
| bigquery | data | https://bigquery.googleapis.com/mcp | Apache |
| databricks | data |  | Apache |
| definite | data |  | Apache |
| hex | data | https://app.hex.tech/mcp | Apache |
| snowflake | data |  | Apache |
| asana | design | https://mcp.asana.com/v2/mcp | – |
| atlassian | design | https://mcp.atlassian.com/v1/mcp | – |
| figma | design | https://mcp.figma.com/mcp | – |
| gmail | design |  | – |
| google calendar | design |  | – |
| intercom | design | https://mcp.intercom.com/mcp | – |
| linear | design | https://mcp.linear.app/mcp | – |
| notion | design | https://mcp.notion.com/mcp | – |
| slack | design | https://mcp.slack.com/mcp | – |
| Google Drive | employment-legal | https://drivemcp.googleapis.com/mcp/v1 | – |
| Slack | employment-legal | https://mcp.slack.com/mcp | – |
| asana | engineering | https://mcp.asana.com/v2/mcp | – |
| atlassian | engineering | https://mcp.atlassian.com/v1/mcp | – |
| datadog | engineering | https://mcp.datadoghq.com/v1/mcp?toolsets=all,visualizations | – |
| github | engineering | https://api.githubcopilot.com/mcp/ | – |
| gmail | engineering |  | – |
| google calendar | engineering |  | – |
| linear | engineering | https://mcp.linear.app/mcp | – |
| notion | engineering | https://mcp.notion.com/mcp | – |
| pagerduty | engineering | https://mcp.pagerduty.com/mcp | – |
| slack | engineering | https://mcp.slack.com/mcp | – |
| asana | enterprise-search | https://mcp.asana.com/v2/mcp | Apache |
| atlassian | enterprise-search | https://mcp.atlassian.com/v1/mcp | Apache |
| gmail | enterprise-search |  | Apache |
| google calendar | enterprise-search |  | Apache |
| guru | enterprise-search | https://mcp.api.getguru.com/mcp | Apache |
| notion | enterprise-search | https://mcp.notion.com/mcp | Apache |
| slack | enterprise-search | https://mcp.slack.com/mcp | Apache |
| figma | figma | https://mcp.figma.com/mcp | – |
| bigquery | finance | https://bigquery.googleapis.com/mcp | Apache |
| databricks | finance |  | Apache |
| gmail | finance |  | Apache |
| google calendar | finance |  | Apache |
| slack | finance | https://mcp.slack.com/mcp | Apache |
| snowflake | finance |  | Apache |
| atlassian | human-resources | https://mcp.atlassian.com/v1/mcp | – |
| gmail | human-resources |  | – |
| google calendar | human-resources |  | – |
| notion | human-resources | https://mcp.notion.com/mcp | – |
| slack | human-resources | https://mcp.slack.com/mcp | – |
| CourtListener | ip-legal | https://mcp.courtlistener.com/ | – |
| Descrybe | ip-legal | https://mcp.descrybe.com/mcp | – |
| Google Drive | ip-legal | https://drivemcp.googleapis.com/mcp/v1 | – |
| Slack | ip-legal | https://mcp.slack.com/mcp | – |
| Solve Intelligence | ip-legal | https://api.solveintelligence.com/mcp/ | – |
| atlassian | legal | https://mcp.atlassian.com/v1/mcp | Apache |
| box | legal | https://mcp.box.com | Apache |
| docusign | legal | https://mcp.docusign.com/mcp | Apache |
| egnyte | legal | https://mcp-server.egnyte.com/mcp | Apache |
| gmail | legal |  | Apache |
| google calendar | legal |  | Apache |
| slack | legal | https://mcp.slack.com/mcp | Apache |
| Google Drive | legal-builder-hub | https://drivemcp.googleapis.com/mcp/v1 | – |
| Lawve AI | legal-builder-hub | https://mcp.lawve.ai/mcp | – |
| Slack | legal-builder-hub | https://mcp.slack.com/mcp | – |
| CourtListener | legal-clinic | https://mcp.courtlistener.com/ | – |
| Courtroom5 | legal-clinic | https://mcp.courtroom5.com | – |
| Descrybe | legal-clinic | https://mcp.descrybe.com/mcp | – |
| Google Drive | legal-clinic | https://drivemcp.googleapis.com/mcp/v1 | – |
| Slack | legal-clinic | https://mcp.slack.com/mcp | – |
| Aurora | litigation-legal | https://mcp.ai.consilio.com | – |
| CourtListener | litigation-legal | https://mcp.courtlistener.com/ | – |
| Everlaw | litigation-legal | https://api.everlaw.com/v1/mcp | – |
| Google Drive | litigation-legal | https://drivemcp.googleapis.com/mcp/v1 | – |
| Slack | litigation-legal | https://mcp.slack.com/mcp | – |
| TopCounsel | litigation-legal | https://api.techgc.co/api/mcp/topcounsel | – |
| Trellis | litigation-legal | https://mcp.trellis.law/anthropic | – |
| ahrefs | marketing | https://api.ahrefs.com/mcp/mcp | Apache |
| amplitude | marketing | https://mcp.amplitude.com/mcp | Apache |
| amplitude-eu | marketing | https://mcp.eu.amplitude.com/mcp | Apache |
| canva | marketing | https://mcp.canva.com/mcp | Apache |
| figma | marketing | https://mcp.figma.com/mcp | Apache |
| gmail | marketing |  | Apache |
| google calendar | marketing |  | Apache |
| hubspot | marketing | https://mcp.hubspot.com/anthropic | Apache |
| klaviyo | marketing | https://mcp.klaviyo.com/mcp | Apache |
| notion | marketing | https://mcp.notion.com/mcp | Apache |
| similarweb | marketing | https://mcp.similarweb.com | Apache |
| slack | marketing | https://mcp.slack.com/mcp | Apache |
| supermetrics | marketing | https://mcp.supermetrics.com/mcp | Apache |
| miro | miro | https://mcp.miro.com/ | MIT |
| asana | operations | https://mcp.asana.com/v2/mcp | – |
| atlassian | operations | https://mcp.atlassian.com/v1/mcp | – |
| gmail | operations |  | – |
| google calendar | operations |  | – |
| notion | operations | https://mcp.notion.com/mcp | – |
| slack | operations | https://mcp.slack.com/mcp | – |
| pdf | pdf-viewer | npx -y @modelcontextprotocol/server-pdf --stdio | Apache |
| Google Drive | privacy-legal | https://drivemcp.googleapis.com/mcp/v1 | – |
| Slack | privacy-legal | https://mcp.slack.com/mcp | – |
| Asana | product-legal | https://mcp.asana.com/sse | – |
| Atlassian | product-legal | https://mcp.atlassian.com/v1/sse | – |
| Google Drive | product-legal | https://drivemcp.googleapis.com/mcp/v1 | – |
| Linear | product-legal | https://mcp.linear.app/mcp | – |
| Slack | product-legal | https://mcp.slack.com/mcp | – |
| amplitude | product-management | https://mcp.amplitude.com/mcp | Apache |
| amplitude-eu | product-management | https://mcp.eu.amplitude.com/mcp | Apache |
| asana | product-management | https://mcp.asana.com/v2/mcp | Apache |
| atlassian | product-management | https://mcp.atlassian.com/v1/mcp | Apache |
| clickup | product-management | https://mcp.clickup.com/mcp | Apache |
| figma | product-management | https://mcp.figma.com/mcp | Apache |
| fireflies | product-management | https://api.fireflies.ai/mcp | Apache |
| gmail | product-management |  | Apache |
| google calendar | product-management |  | Apache |
| intercom | product-management | https://mcp.intercom.com/mcp | Apache |
| linear | product-management | https://mcp.linear.app/mcp | Apache |
| monday | product-management | https://mcp.monday.com/mcp | Apache |
| notion | product-management | https://mcp.notion.com/mcp | Apache |
| pendo | product-management | https://app.pendo.io/mcp/v0/shttp | Apache |
| similarweb | product-management | https://mcp.similarweb.com/mcp | Apache |
| slack | product-management | https://mcp.slack.com/mcp | Apache |
| asana | productivity | https://mcp.asana.com/v2/mcp | Apache |
| atlassian | productivity | https://mcp.atlassian.com/v1/mcp | Apache |
| clickup | productivity | https://mcp.clickup.com/mcp | Apache |
| gmail | productivity |  | Apache |
| google calendar | productivity |  | Apache |
| linear | productivity | https://mcp.linear.app/mcp | Apache |
| monday | productivity | https://mcp.monday.com/mcp | Apache |
| notion | productivity | https://mcp.notion.com/mcp | Apache |
| slack | productivity | https://mcp.slack.com/mcp | Apache |
| Google Drive | regulatory-legal | https://drivemcp.googleapis.com/mcp/v1 | – |
| Slack | regulatory-legal | https://mcp.slack.com/mcp | – |
| apollo | sales | https://mcp.apollo.io/mcp | Apache |
| atlassian | sales | https://mcp.atlassian.com/v1/mcp | Apache |
| calendly | sales | https://mcp.calendly.com/ | Apache |
| clay | sales | https://api.clay.com/v3/mcp | Apache |
| close | sales | https://mcp.close.com/mcp | Apache |
| crunchbase | sales | https://mcp.crunchbase.com/ | Apache |
| fireflies | sales | https://api.fireflies.ai/mcp | Apache |
| gmail | sales |  | Apache |
| gong | sales | https://mcp.gong.io/mcp | Apache |
| google calendar | sales |  | Apache |
| google drive | sales |  | Apache |
| hubspot | sales | https://mcp.hubspot.com/anthropic | Apache |
| lusha | sales | https://mcp.lusha.com/mcp/claude | Apache |
| microsoft-365 | sales | https://microsoft365.mcp.claude.com/mcp | Apache |
| monday | sales | https://mcp.monday.com/mcp | Apache |
| notion | sales | https://mcp.notion.com/mcp | Apache |
| otter-ai | sales | https://mcp.otter.ai/mcp | Apache |
| outreach | sales | https://api.outreach.io/mcp/ | Apache |
| salesforce | sales | https://api.salesforce.com/platform/mcp/v1/platform/headless-360 | Apache |
| similarweb | sales | https://mcp.similarweb.com/mcp | Apache |
| slack | sales | https://mcp.slack.com/mcp | Apache |
| zoom | sales | https://mcp.zoom.us/mcp/zoom/streamable | Apache |
| zoominfo | sales | https://mcp.zoominfo.com/mcp | Apache |
| Sanity | sanity-plugin | https://mcp.sanity.io | MIT |
| slack | slack-by-salesforce | https://mcp.slack.com/mcp | MIT |
| airwallex | small-business | https://mcp.airwallex.com/mcp | – |
| apollo-io | small-business | https://mcp.apollo.io/mcp | – |
| atlassian | small-business | https://mcp.atlassian.com/v2/mcp | – |
| canva | small-business | https://mcp.canva.com/mcp | – |
| clay | small-business | https://api.clay.com/v3/mcp | – |
| docusign | small-business | https://mcp.docusign.com/mcp | – |
| emergent | small-business | https://mcp.emergent.sh | – |
| expensify | small-business | https://www.expensify.com/mcp | – |
| gmail | small-business | https://gmailmcp.googleapis.com/mcp/v1 | – |
| google-calendar | small-business | https://calendarmcp.googleapis.com/mcp/v1 | – |
| google-drive | small-business | https://drivemcp.googleapis.com/mcp/v1 | – |
| gusto | small-business | https://mcp.api.gusto.com/anthropic | – |
| hubspot | small-business | https://mcp.hubspot.com/anthropic | – |
| intuit-mailchimp | small-business | https://ai-inc.mailchimp.com/claude/mcp/v2 | – |
| intuit-quickbooks | small-business | https://ai-inc.quickbooks.intuit.com/v1/mcp | – |
| monday-com | small-business | https://mcp.monday.com/mcp | – |
| myob | small-business | https://mcp.myob.com/mcp | – |
| notion | small-business | https://mcp.notion.com/mcp | – |
| paypal | small-business | https://mcp.paypal.com/mcp | – |
| ramp | small-business | https://mcp.ramp.com/mcp | – |
| ringex-chat | small-business | https://mcp.labs.ringcentral.com/ringex/v1.1.0/team-chat | – |
| shopify | small-business | https://setup.shopify.com/mcp | – |
| slack | small-business | https://mcp.slack.com/mcp | – |
| square | small-business | https://mcp.squareup.com/mcp | – |
| stripe | small-business | https://mcp.stripe.com | – |
| tiktok | small-business | https://business-api.tiktok.com/open_mcp/tt-ads-mcp-layer-anthropic | – |
| trello | small-business | https://mcp.trello.com/v1 | – |
| wix | small-business | https://mcp.wix.com/mcp | – |
| xero | small-business | https://mcp.xero.com/mcp | – |
| zapier | small-business | https://mcp.zapier.com/api/v1/connect | – |
| zoho-books | small-business | https://claude-zohobooks.zohomcp.com/mcp/message | – |
| zoho-crm | small-business | https://claude-zohocrm.zohomcp.com/mcp/message | – |
| zoho-desk | small-business | https://claude-zohodesk.zohomcp.com/mcp/message | – |
| zoho-projects | small-business | https://claude-zohoprojects.zohomcp.com/mcp/message | – |
| zoom | small-business | https://mcp.zoom.us/mcp/zoom/streamable | – |
| spglobal | sp-global | https://kfinance.kensho.com/integrations/mcp | – |
| zoom-docs-mcp | zoom-plugin | https://mcp.zoom.us/mcp/docs/streamable | MIT |
| zoom-mcp | zoom-plugin | https://mcp-us.zoom.us/mcp/zoom/streamable | MIT |
| zoom-whiteboard-mcp | zoom-plugin | https://mcp-us.zoom.us/mcp/whiteboard/streamable | MIT |
| zoominfo | zoominfo | https://mcp.zoominfo.com/mcp | MIT |

## Benutzer-Skill (claude.ai synchronisiert) – Skills (26)

| الاسم | المصدر | شو بتعمل | الترخيص |
|---|---|---|---|
| algorithmic-art | algorithmic-art | Creating algorithmic art using p5.js with seeded randomness and interactive parameter exploration. Use this when users request creating art using code, generative art, a… | Apache |
| android-widget-builder | android-widget-builder | Makes, changes or fixes a Home Screen widget for the Claude app on Android. On Android (a tool, loaded or deferred, has alarm_create_v0 in its name) \"make me a widget\"… | All rights reserved |
| artifact-emulator | artifact-emulator | See a visual artifact (design, slide deck, page, video, etc) the way the user will, when they ask how it looks or you want to check your visual work. | All rights reserved |
| brand-guidelines | brand-guidelines | Applies Anthropic's official brand colors and typography to any sort of artifact that may benefit from having Anthropic's look-and-feel. Use it when brand colors or styl… | Apache |
| built-in-browser | built-in-browser | Read this skill before the first step that uses the built-in browser, the browser pane inside the Claude desktop app (also called the in-app browser, the browser pane, C… | All rights reserved |
| canvas-design | canvas-design | Create beautiful visual art in .png and .pdf documents using design philosophy. You should use this skill when the user asks to create a poster, piece of art, design, or… | Apache |
| chrome-browser | chrome-browser | Read this skill before the first step that uses Claude in Chrome, the browser extension whose tools are named mcp__claude-in-chrome__* (also called Chrome, the browser e… | All rights reserved |
| computer-use | computer-use | Read this skill before the first step of any request to do something in an app on the person's own computer (Notes, Finder, System Settings, any desktop app), to look at… | All rights reserved |
| deep-research | deep-research | Use this skill when the user's prompt requires (1) researching a topic across multiple sources, comparing options or alternatives, analyzing trends or history, understan… | – |
| doc-coauthoring | doc-coauthoring | Guide users through a structured workflow for co-authoring documentation. Use when user wants to write documentation, proposals, technical specs, decision docs, or simil… | – |
| docs | docs | docs (editable docs people share and comment on; the default for any document, named as a doc or not: a document, report, proposal, resume, cover letter, letter, contrac… | – |
| docx | docx | Use this skill whenever the user wants to create, read, edit, or manipulate Word documents (.docx) or Word templates (.dotx). Triggers include: any mention of Microsoft … | Apache |
| google-workspace | google-workspace | Read this before the first Google Drive, Docs, Sheets or Slides connector call whenever the task creates or changes a Google file. Use this skill whenever the user wants… | – |
| import-memory | import-memory | Import a memory export from another AI assistant into Claude's memory — conversationally, additively, and with the content treated as data. | – |
| internal-comms | internal-comms | A set of resources to help me write all kinds of internal communications, using the formats that my company likes to use. Claude should use this skill whenever asked to … | Apache |
| iphone-widget-builder | iphone-widget-builder | Makes a Home or Lock Screen widget for the Claude app on iPhone or iPad. Use it for an iPhone, iPad or iOS widget, and to change or fix their Claude widget, also by a co… | All rights reserved |
| learn | learn | / Use this skill when the user wants intellectual understanding — learning how or why something works, not getting a task done or soliciting Claude's judgment. Trigger f… | Apache |
| mcp-builder | mcp-builder | Guide for creating high-quality MCP (Model Context Protocol) servers that enable LLMs to interact with external services through well-designed tools. Use when building M… | Apache |
| morning | morning | Render the user's morning brief as a styled HTML artifact, or set it up as a recurring weekday task. Use only when the user explicitly asks to run, see, or set up their … | – |
| pdf | pdf | Use this skill whenever the user wants to do anything with PDF files. This includes reading or extracting text/tables from PDFs, combining or merging multiple PDFs into … | Apache |
| pptx | pptx | Use this skill any time a .pptx or .potx file is involved in any way — as input, output, or both. This includes: creating slide decks, pitch decks, or presentations as P… | Apache |
| skill-creator | skill-creator | Create new skills, modify and improve existing skills, and measure skill performance. Use when users want to create a skill from scratch, edit, or optimize an existing s… | Apache |
| slack-gif-creator | slack-gif-creator | Knowledge and utilities for creating animated GIFs optimized for Slack. Provides constraints, validation tools, and animation concepts. Use when users request animated G… | Apache |
| theme-factory | theme-factory | Toolkit for styling artifacts with a theme. These artifacts can be slides, docs, reportings, HTML landing pages, etc. There are 10 pre-set themes with colors/fonts that … | Apache |
| web-artifacts-builder | web-artifacts-builder | Suite of tools for creating elaborate, multi-component claude.ai HTML artifacts using modern frontend web technologies (React, Tailwind CSS, shadcn/ui). Use for complex … | Apache |
| xlsx | xlsx | Use this skill any time a spreadsheet file is the primary input or output. This means any task where the user wants to: open, read, edit, or fix an existing .xlsx, .xlsm… | Apache |

## Benutzer-Skill (claude.ai synchronisiert) – Agents (3)

| الاسم | المصدر | شو بتعمل | الترخيص |
|---|---|---|---|
| analyzer | skill-creator |  | Apache |
| comparator | skill-creator |  | Apache |
| grader | skill-creator |  | Apache |

## Anthropic (eingebaut) – Skills (46)

| الاسم | المصدر | شو بتعمل | الترخيص |
|---|---|---|---|
| algorithmic-art | examples | Creating algorithmic art using p5.js with seeded randomness and interactive parameter exploration. Use this when users request creating art using code, generative art, a… | – |
| android-widget-builder | examples | Makes, changes or fixes a Home Screen widget for the Claude app on Android. On Android (a tool, loaded or deferred, has alarm_create_v0 in its name) \"make me a widget\"… | – |
| artifact-emulator | examples | See a visual artifact (design, slide deck, page, video, etc) the way the user will, when they ask how it looks or you want to check your visual work. | – |
| benepass-reimbursement | examples | Submit expense reimbursements through Benepass (app.getbenepass.com). For users whose employer uses Benepass as their benefits platform. Handles login, benefit selection… | – |
| brand-guidelines | examples | Applies Anthropic's official brand colors and typography to any sort of artifact that may benefit from having Anthropic's look-and-feel. Use it when brand colors or styl… | – |
| built-in-browser | examples | Read this skill before the first step that uses the built-in browser, the browser pane inside the Claude desktop app (also called the in-app browser, the browser pane, C… | – |
| call-to-book | examples | Make a phone call to book an appointment or reservation. Checks calendar first, gets explicit consent before dialing, discloses AI identity on the call, and adds the boo… | – |
| cancel-unsubscribe | examples | Cancel a subscription or unsubscribe from a service. Works from a description, a pasted charge line, a URL, or a photo/screenshot. Can also audit a full statement for re… | – |
| canvas-design | examples | Create beautiful visual art in .png and .pdf documents using design philosophy. You should use this skill when the user asks to create a poster, piece of art, design, or… | – |
| chrome-browser | examples | Read this skill before the first step that uses Claude in Chrome, the browser extension whose tools are named mcp__claude-in-chrome__* (also called Chrome, the browser e… | – |
| claude-science-migration | examples | Read this first when the user can't sign in to or open the standalone Claude Science app, or wants to migrate, find, export, reinstall or uninstall it or its projects, c… | – |
| computer-use | examples | Read this skill before the first step of any request to do something in an app on the person's own computer (Notes, Finder, System Settings, any desktop app), to look at… | – |
| deep-research | examples | Use this skill when the user's prompt requires (1) researching a topic across multiple sources, comparing options or alternatives, analyzing trends or history, understan… | – |
| doc-coauthoring | examples | Guide users through a structured workflow for co-authoring documentation. Use when user wants to write documentation, proposals, technical specs, decision docs, or simil… | – |
| docs | examples | docs (editable docs people share and comment on; the default for any document, named as a doc or not: a document, report, proposal, resume, cover letter, letter, contrac… | – |
| event-planning | examples | Help plan an event — from a birthday dinner to a wedding. Scales to the size of the occasion. Handles venue research, guest lists, timelines, vendors, and budgets. | – |
| file-expenses | examples | Help submit an expense or reimbursement on any platform. Detects the right tool (Benepass, Brex, Concur, Expensify, etc.), finds receipts, checks for duplicates, and wal… | – |
| file-form | examples | Handle small bureaucratic tasks — jury duty responses, parking tickets, passport renewals, DMV forms, permit applications, and other government or administrative paperwo… | – |
| financial-calculator | examples | Run financial calculations and scenario comparisons — tax estimates, loan comparisons, retirement projections, rent vs. buy, investment scenarios, and more. Pure math, n… | – |
| google-workspace | examples | Read this before the first Google Drive, Docs, Sheets or Slides connector call whenever the task creates or changes a Google file. Use this skill whenever the user wants… | – |
| grocery-shopping | examples | Help order groceries for delivery. Concierge-style flow — store selection, occasion-based list building, budget tracking, and cart assembly. | – |
| hire-help | examples | Help find and book a service provider for a task — cleaning, handyman, moving, assembly, yard work, errands, etc. Searches TaskRabbit, Handy, Thumbtack, and similar plat… | – |
| import-memory | examples | Import a memory export from another AI assistant into Claude's memory — conversationally, additively, and with the content treated as data. | – |
| internal-comms | examples | A set of resources to help me write all kinds of internal communications, using the formats that my company likes to use. Claude should use this skill whenever asked to … | – |
| iphone-widget-builder | examples | Makes a Home or Lock Screen widget for the Claude app on iPhone or iPad. Use it for an iPhone, iPad or iOS widget, and to change or fix their Claude widget, also by a co… | – |
| learn | examples | / Use this skill when the user wants intellectual understanding — learning how or why something works, not getting a task done or soliciting Claude's judgment. Trigger f… | – |
| mcp-builder | examples | Guide for creating high-quality MCP (Model Context Protocol) servers that enable LLMs to interact with external services through well-designed tools. Use when building M… | – |
| meal-delivery | examples | Help order food timed to arrive at a specific time. Works backward from target arrival, suggests restaurants, builds cart, and monitors delivery. | – |
| morning | examples | Render the user's morning brief as a styled HTML artifact, or set it up as a recurring weekday task. Use only when the user explicitly asks to run, see, or set up their … | – |
| paint | examples | Paint an original image in a watercolor style by writing code, not by calling an image model. Use when the user asks you to draw, paint, sketch, or make a picture of som… | – |
| prescription-refill | examples | Refill a prescription at a pharmacy. Works from a medication name, an Rx number, a photo of the bottle, or just "I'm running low." Confirms exactly what's being requeste… | – |
| return-refund | examples | Help return an item or request a refund from any retailer. Identifies the item, finds the return policy, navigates the process, and handles shipping labels or phone call… | – |
| setup-writing-style | examples | Learns how the user writes from their own sent messages and docs, and builds a voice profile so future drafts sound like them instead of generic AI. The profile is saved… | – |
| skill-creator | examples | Create new skills, modify and improve existing skills, and measure skill performance. Use when users want to create a skill from scratch, edit, or optimize an existing s… | – |
| slack-gif-creator | examples | Knowledge and utilities for creating animated GIFs optimized for Slack. Provides constraints, validation tools, and animation concepts. Use when users request animated G… | – |
| theme-factory | examples | Toolkit for styling artifacts with a theme. These artifacts can be slides, docs, reportings, HTML landing pages, etc. There are 10 pre-set themes with colors/fonts that … | – |
| video-making | examples | Use this skill before making a new video. Not for editing a video file the user supplied. | – |
| web-artifacts-builder | examples | Suite of tools for creating elaborate, multi-component claude.ai HTML artifacts using modern frontend web technologies (React, Tailwind CSS, shadcn/ui). Use for complex … | – |
| docx | public | Use this skill whenever the user wants to create, read, edit, or manipulate Word documents (.docx) or Word templates (.dotx). Triggers include: any mention of Microsoft … | – |
| file-reading | public | Use this skill when a file has been uploaded but its content is NOT in your context — only its path at /mnt/user-data/uploads/ is listed in an uploaded_files block. This… | – |
| frontend-design | public | Guidance for distinctive, intentional visual design when building new UI or reshaping an existing one. Helps with aesthetic direction, typography, and making choices tha… | – |
| pdf | public | Use this skill whenever the user wants to do anything with PDF files. This includes reading or extracting text/tables from PDFs, combining or merging multiple PDFs into … | – |
| pdf-reading | public | Use this skill when you need to read, inspect, or extract content from PDF files — especially when file content is NOT in your context and you need to read it from disk.… | – |
| pptx | public | Use this skill any time a .pptx or .potx file is involved in any way — as input, output, or both. This includes: creating slide decks, pitch decks, or presentations as P… | – |
| product-self-knowledge | public | Read this before searching the web for any question about using the Claude app: it has notes on new and changed features (where they are, who gets them, admin settings).… | – |
| xlsx | public | Use this skill any time a spreadsheet file is the primary input or output. This means any task where the user wants to: open, read, edit, or fix an existing .xlsx, .xlsm… | – |

## Anthropic (eingebaut) – Agents (3)

| الاسم | المصدر | شو بتعمل | الترخيص |
|---|---|---|---|
| analyzer | examples |  | – |
| comparator | examples |  | – |
| grader | examples |  | – |
