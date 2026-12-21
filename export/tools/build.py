import json, re, shutil, zipfile, collections
from pathlib import Path

INV = Path(__file__).parent
OUT = INV / "export"
shutil.rmtree(OUT, ignore_errors=True)
OUT.mkdir()
items = json.load(open(INV / "clean.json"))
SECRET = re.compile(r"(sk-[A-Za-z0-9]{20,}|ghp_[A-Za-z0-9]{30,}|AKIA[0-9A-Z]{16}|-----BEGIN [A-Z ]*PRIVATE KEY)")

def short(t, n=170):
    t = re.sub(r"\s+", " ", (t or "").replace("|", "/")).strip()
    return t if len(t) <= n else t[:n - 1] + "…"

GROUP_ORDER = ["Repo skills-copilot-codespaces-vscode", "Repo Byblos-CRM", "Repo Crm.byblos",
               "Benutzer-Skill (~/.claude/skills)", "Plugin (GitHub-Marktplatz)",
               "Plugin (claude.ai synchronisiert)", "Benutzer-Skill (claude.ai synchronisiert)", "Anthropic (eingebaut)"]
KIND = {"skill": "Skills", "agent": "Agents", "command": "Befehle (/…)", "mcp": "MCP-Server (Verbindungen)"}

# ── 1. Übersicht ──
by = collections.defaultdict(list)
for i in items:
    by[(i["group"], i["kind"])].append(i)
counts = collections.Counter(i["kind"] for i in items)
plugins = sorted({i["source"] for i in items if i["group"].startswith("Plugin")})
L = ["# كل المهارات والإضافات – Byblos (Bestandsaufnahme)", "",
     "تاريخ الفحص: 2026-12-21. مفحوص آلياً من الملفات الموجودة فعلاً بجلسة Claude Code.", "",
     f"**المجموع:** {counts['skill']} مهارة (Skills) · {counts['agent']} Agent · {counts['command']} أمر · "
     f"{counts['mcp']} اتصال MCP · {len(plugins)} إضافة (Plugin).", "",
     "**الترخيص:** MIT / Apache = مسموح تنسخه وتستعمله (مع ذكر الترخيص). فاضي = غير معروف، استعمله بس جوا Claude.", "",
     "## المحتوى", ""]
for g in GROUP_ORDER:
    ks = [k for k in KIND if by.get((g, k))]
    if ks:
        L.append(f"- {g}: " + ", ".join(f"{len(by[(g, k)])} {KIND[k]}" for k in ks))
L += ["", "## الاتصالات (Connectors) بحساب claude.ai", "",
      "هدول مش ملفات، هدول حسابات مربوطة بـ claude.ai. بتشتغل بس جوا Claude:", "",
      "- **شغّالة:** Gmail, Google Drive, Outlook, Canva, Figma, Gamma, Lucid, Adobe for creativity, Cloudflare, Vercel, "
      "Supabase, PlanetScale, WordPress.com, Lovable, Jotform, IFTTT, AgentMail, Read AI, SlidesGPT, Supermetrics, G2, "
      "Clarify, Vibe Prospecting, ZipRecruiter, LinkedIn Hiring Pro, Legal Data Hunter, Microsoft Learn, Malwarebytes, "
      "PDF Viewer, Privacy.com, lastminute.com, AWS Marketplace, ChEMBL, Anthropic Economic Index, Claude Docs.",
      "- **بدها تسجيل دخول:** Craft, HubSpot, Mintlify, Replit, SignNow, Tropic, Datadog, BigQuery.",
      "- **ما عم تتصل:** Byblos_Sicherheitsdienst_Service (خطأ 503 من السيرفر).", ""]
for g in GROUP_ORDER:
    for k in KIND:
        rows = by.get((g, k))
        if not rows:
            continue
        L += [f"## {g} – {KIND[k]} ({len(rows)})", "", "| الاسم | المصدر | شو بتعمل | الترخيص |", "|---|---|---|---|"]
        for r in sorted(rows, key=lambda r: (r["source"], r["name"])):
            L.append(f"| {r['name']} | {r['source']} | {short(r['description'])} | {r['license'] or '–'} |")
        L.append("")
(OUT / "ALLE_SKILLS.md").write_text("\n".join(L), encoding="utf-8")

# ── 2. Export der Inhalte (eigene + MIT/Apache) ──
exp = OUT / "skills_export"
copied, skipped, flagged = [], [], []
seen = set()
for i in items:
    if i["kind"] not in ("skill", "agent", "command"):
        continue
    own = i["group"].startswith("Repo") or i["group"] == "Benutzer-Skill (~/.claude/skills)"
    free = i["license"] in ("MIT", "Apache", "Apache-2.0")
    if i["group"] in ("Anthropic (eingebaut)", "Benutzer-Skill (claude.ai synchronisiert)") or not (own or free):
        skipped.append(i); continue
    key = (i["kind"], i["name"]) if own else (i["source"], i["kind"], i["name"])
    if key in seen:
        continue
    seen.add(key)
    src = Path(i["path"])
    text = src.read_text(encoding="utf-8", errors="ignore")
    if SECRET.search(text):
        flagged.append(i["path"]); continue
    folder = "byblos" if own else re.sub(r"[^\w.-]", "_", i["source"].split("@")[0])
    sub = {"skill": "skills", "agent": "agents", "command": "commands"}[i["kind"]]
    dest = exp / folder / sub / (f"{i['name']}.md" if i["kind"] != "skill" else f"{i['name']}/SKILL.md")
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(text, encoding="utf-8")
    copied.append((folder, i))
    if not own:
        root = src
        while root.parent != root and not any((root / n).exists() for n in ("LICENSE", "LICENSE.md", "LICENSE.txt")):
            root = root.parent
        for n in ("LICENSE", "LICENSE.md", "LICENSE.txt"):
            if (root / n).exists() and not (exp / folder / "LICENSE").exists():
                shutil.copy(root / n, exp / folder / "LICENSE")

# Ein-Datei-Version der eigenen Byblos-Skills
own_skills = sorted((i for f, i in copied if f == "byblos" and i["kind"] == "skill"), key=lambda i: i["name"])
B = ["# Byblos – alle eigenen Skills in einer Datei", "",
     "Zum Einfügen in ChatGPT (Wissensdatei), Gemini, Copilot oder andere KI-Assistenten.", ""]
for i in own_skills:
    body = re.sub(r"^---.*?---\s*", "", Path(i["path"]).read_text(encoding="utf-8", errors="ignore"), flags=re.S)
    B += [f"\n\n---\n\n# SKILL: {i['name']}", "", f"**Wann benutzen:** {short(i['description'], 600)}", "", body.strip()]
(OUT / "BYBLOS_SKILLS_KOMPLETT.md").write_text("\n".join(B), encoding="utf-8")

print("copied", len(copied), "skipped", len(skipped), "flagged", flagged)
print("own skills", len(own_skills), "size", (OUT / "BYBLOS_SKILLS_KOMPLETT.md").stat().st_size)
json.dump({"copied": len(copied), "skipped": len(skipped), "own": len(own_skills)}, open(INV / "stats.json", "w"))
