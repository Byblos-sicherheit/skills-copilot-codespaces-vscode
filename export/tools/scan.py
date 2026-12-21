import json, re, sys
from pathlib import Path

def front(p):
    t = p.read_text(encoding="utf-8", errors="ignore")
    m = re.match(r"^---\s*\n(.*?)\n---", t, re.S)
    d = {}
    if m:
        cur = None
        for line in m.group(1).splitlines():
            mm = re.match(r"^([A-Za-z_-]+):\s*(.*)$", line)
            if mm:
                cur = mm.group(1); d[cur] = mm.group(2).strip().strip('"').strip("'")
            elif cur and line.startswith((" ", "\t")):
                d[cur] += " " + line.strip()
    return d

def lic(root):
    for name in ("LICENSE", "LICENSE.md", "LICENSE.txt"):
        f = root / name
        if f.exists():
            first = f.read_text(errors="ignore").strip().splitlines()[0:3]
            s = " ".join(first)
            for k in ("MIT", "Apache", "BSD", "GPL", "Mozilla", "proprietary", "All rights reserved"):
                if k.lower() in s.lower(): return k
            return s[:40]
    pj = root / ".claude-plugin" / "plugin.json"
    if pj.exists():
        try:
            j = json.loads(pj.read_text()); 
            if j.get("license"): return j["license"]
        except Exception: pass
    return ""

items = []
def add(group, source, root, kind="skill"):
    for sk in sorted(root.glob("**/SKILL.md")):
        if "node_modules" in sk.parts or ".trash" in sk.parts: continue
        f = front(sk)
        items.append({"group": group, "source": source, "kind": kind, "name": f.get("name") or sk.parent.name,
                      "description": f.get("description", ""), "path": str(sk), "license": lic(root)})
    for ag in sorted(root.glob("**/agents/*.md")):
        if "node_modules" in ag.parts: continue
        f = front(ag)
        items.append({"group": group, "source": source, "kind": "agent", "name": f.get("name") or ag.stem,
                      "description": f.get("description", ""), "path": str(ag), "license": lic(root)})
    for cmd in sorted(root.glob("**/commands/*.md")):
        if "node_modules" in cmd.parts: continue
        f = front(cmd)
        items.append({"group": group, "source": source, "kind": "command", "name": cmd.stem,
                      "description": f.get("description", ""), "path": str(cmd), "license": lic(root)})
    for mcp in list(root.glob(".mcp.json")) + list(root.glob("*/.mcp.json")):
        try: servers = json.loads(mcp.read_text()).get("mcpServers", {})
        except Exception: servers = {}
        for name, cfg in servers.items():
            items.append({"group": group, "source": source, "kind": "mcp", "name": name,
                          "description": cfg.get("url") or " ".join([cfg.get("command", "")] + cfg.get("args", []))[:120],
                          "path": str(mcp), "license": lic(root)})

home = Path("/root/.claude")
# synced plugins (Anthropic-Marketplace / Org)
for sd in sorted(d for d in (home / "plugins/synced").iterdir() if d.is_dir()):
    for plug in sorted(p for p in sd.iterdir() if p.is_dir()):
        add("Plugin (claude.ai synchronisiert)", plug.name, plug)
# cache plugins (aus GitHub-Marktplätzen, in settings.json)
for mkt in sorted(d for d in (home / "plugins/cache").iterdir() if d.is_dir()):
    for plug in sorted(p for p in mkt.iterdir() if p.is_dir()):
        vers = sorted(v for v in plug.iterdir() if v.is_dir())
        if vers: add("Plugin (GitHub-Marktplatz)", f"{plug.name}@{mkt.name}", vers[-1])
# user skills
for sk in sorted((home / "skills").iterdir()):
    if sk.name in ("synced", ".trash"): continue
    if sk.is_dir(): add("Benutzer-Skill (~/.claude/skills)", sk.name, sk)
for sd in sorted(d for d in (home / "skills/synced").glob("*") if d.is_dir()):
    for sk in sorted(p for p in sd.iterdir() if p.is_dir()):
        add("Benutzer-Skill (claude.ai synchronisiert)", sk.name, sk)
# repo skills
for repo in ("Byblos-CRM", "Crm.byblos", "skills-copilot-codespaces-vscode"):
    add(f"Repo {repo}", repo, Path("/home/user") / repo / ".claude")
# anthropic built-in
for base in ("/mnt/skills/public", "/mnt/skills/examples"):
    add("Anthropic (eingebaut)", Path(base).name, Path(base))
json.dump(items, open(sys.argv[1], "w"), ensure_ascii=False, indent=1)
from collections import Counter
print(len(items)); print(Counter((i["group"], i["kind"]) for i in items))
