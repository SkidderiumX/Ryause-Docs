import json, pathlib, html, sys
sys.path.insert(0, r"C:\Users\dinhv\AppData\Local\Temp\opencode")
import docs_content as C

DATA = json.loads(pathlib.Path(r"C:\Users\dinhv\AppData\Local\Temp\opencode\docs_modules.json").read_text(encoding="utf-8"))
OUT = pathlib.Path(r"C:\Users\dinhv\IdeaProjects\Ryause\Ryause Docs")
CAT_LABELS = {
    "combat": "Combat", "movement": "Movement", "player": "Player", "world": "World",
    "render": "Render", "network": "Network", "minigames": "Minigames", "other": "Other",
    "client": "Client", "profiles": "Profiles", "scripts": "Scripts",
}
CAT_ORDER = ["combat", "movement", "player", "world", "render", "network", "minigames", "other", "client", "profiles", "scripts"]
CAT_INTRO = {
    "combat": "Fight assistance: aiming, hitting, blocking and knockback control.",
    "movement": "How you move: speed, flight, jumping and momentum tricks.",
    "player": "Player utilities: scaffolding, clutching, inventory and self-aid.",
    "world": "World interaction: ESP, markers and block utilities.",
    "render": "Visuals: HUD, overlays, tracers, animations and camera effects.",
    "network": "Packet-level tools: lag, blink, freezing and connection state.",
    "minigames": "Game-mode helpers for BedWars, Duels, SkyWars and friends.",
    "other": "Miscellaneous quality-of-life modules.",
    "client": "Client settings: GUI, chat, IRC and account handling.",
    "profiles": "Profile management: create, load and browse saved configs.",
    "scripts": "User Java scripts loaded from <code>.minecraft/keystrokes/scripts/</code>.",
}

def esc(s): return html.escape(str(s))

def setting_line(s):
    t = s["type"]
    name = esc(s["name"])
    if t == "desc":
        return f'<li><em>{name}</em></li>'
    if t == "group":
        return f'<li><strong>{name}</strong></li>'
    if t == "note":
        opts = ", ".join(esc(o) for o in s.get("options", []))
        return f'<li><strong>{name}</strong> <span class="opts">— {opts}</span></li>'
    if t == "mode":
        opts = ", ".join(esc(o) for o in s.get("options", []))
        return f'<li><code>{name}</code> (mode) <span class="opts">— {opts}</span></li>'
    if t == "toggle":
        return f'<li><code>{name}</code> (toggle, default {"on" if s.get("default") else "off"})</li>'
    if t == "slider":
        rng = s.get("range") or []
        extra = ""
        if rng: extra += f' <span class="opts">[{esc(rng[0])} … {esc(rng[1])}{esc(s.get("suffix",""))}]</span>'
        if s.get("default") is not None: extra += f' <span class="opts">default {esc(s["default"])}</span>'
        return f'<li><code>{name}</code> (slider{extra})</li>'
    return f'<li><code>{name}</code></li>'

def module_card(m, cat):
    name = m.get("name") or "?"
    desc = ""
    for s in m["settings"]:
        if s["type"] == "desc":
            desc = f'<p class="desc">{esc(s["name"])}</p>'
            break
    settings = [s for s in m["settings"] if s["type"] != "desc"]
    items = "".join(setting_line(s) for s in settings) or '<li><span class="opts">No settings — toggle with its keybind.</span></li>'
    spec = C.SPECIFIC.get(name)
    purpose = spec[0] if spec else C.PURPOSE.get(cat, "Ryause module.")
    if name == "Scaffold":
        purpose = ("Bridges gaps automatically by placing blocks under you as you walk. "
                   "Mode slider switches between Classic (original Scaffold + Snap telly/keep-Y/fast modes, "
                   "fake rotations, editable block counter) and Modern (raven-bS port: Telly Short/Long, "
                   "Keep Y A/B, sprint policy, ice-aware slot selection).")
    how = spec[1] if spec else C.HOW.get(cat, "Enable it in the ClickGUI and adjust its settings.")
    if name == "Scaffold":
        how = ("Mode → Classic or Modern first. Classic: set Rotation (Strict/Smooth/Snap…), enable Tower/SafeWalk as needed, "
               "hold blocks and walk at an edge. Modern: set Telly/Keep Y, optionally Sneak, drag the counter via Edit position. "
               "Bind the module if you toggle it mid-bridge.")
    recommend = spec[2] if spec else C.RECOMMEND.get(cat, "Start from defaults; change one setting at a time.")
    if name == "Scaffold":
        recommend = ("Classic: Rotation Strict/Smooth, Fast scaffold off, Multi-place on. Modern: Telly Short, "
                     "Sprint on, Rotation (fake) Smooth, Edge distance 0.13 / Sneak delay 80 ms. "
                     "Raise speeds only on practice/singleplayer first.")
    search = ((name) + " " + (m.get("cls") or "") + " " + purpose + " " + " ".join(s["name"] for s in settings)).lower()
    badge = '<span class="badge">lite</span>' if m.get("lite") else ""
    return (f'<div class="module-card" data-search="{esc(search)}">'
            f'<h3>{esc(name)}{badge}</h3>'
            f'<div class="meta">internal id <code>{esc(m.get("cls") or "?")}</code></div>'
            f'{desc}'
            f'<p><strong>Purpose:</strong> {esc(purpose)}</p>'
            f'<p><strong>How to use:</strong> {esc(how)}</p>'
            f'<p><strong>Recommended:</strong> {esc(recommend)}</p>'
            f'<ul>{items}</ul></div>')

def page(title, body, active="modules"):
    nav = [("index.html", "Home"), ("modules.html", "Modules"), ("script-api.html", "Script API"),
           ("how-to.html", "How-to"), ("faq.html", "FAQ")]
    links = "".join(
        f'<a href="{href}"{" class=\"active\" style=\"color:var(--accent)\"" if key == active else ""}>{label}</a>'
        for href, label, key in [(n[0], n[1], n[0].replace(".html", "")) for n in nav])
    side = ""
    for cat in CAT_ORDER:
        if cat not in DATA["categories"]: continue
        side += f'<h4><a href="#cat-{cat}">{CAT_LABELS.get(cat, cat)}</a></h4>'
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)} · Ryause Docs</title>
<link rel="stylesheet" href="assets/docs.css">
</head>
<body>
<header class="topbar">
  <a class="brand" href="index.html">Ryause Docs</a>
  <nav>{links}</nav>
  <span class="spacer"></span>
  <span class="search"><input id="docs-search" type="search" placeholder="Search docs…"></span>
</header>
<div class="layout">
  <aside class="sidebar">{side}</aside>
  <main>{body}</main>
</div>
<footer class="footer">Ryause b2 documentation · AGPL-3.0 · <a href="https://github.com/SkidderiumX/Ryause-Docs">Source</a></footer>
<script src="assets/docs.js"></script>
</body>
</html>
"""

# ---- modules.html ----
sections = []
for cat in CAT_ORDER:
    mods = DATA["categories"].get(cat)
    if not mods: continue
    cards = "".join(module_card(m, cat) for m in mods)
    sections.append(
        f'<section id="cat-{cat}" data-search-section><h2>{CAT_LABELS.get(cat, cat)} '
        f'<span class="opts">({len(mods)})</span></h2><p class="lead">{esc(CAT_INTRO.get(cat, ""))}</p>{cards}</section>')
body = (f'<h1>Modules</h1><p class="lead">All {DATA["total"]} modules ({DATA["totalSettings"]} settings). '
        f'Search filters live; <span class="badge">lite</span> = settings are defined in code instead of the GUI registry. '
        f'Press a module\'s keybind (ClickGUI → bind) to toggle it.</p>'
        f'<p id="result-count" class="lead"></p>'
        + "".join(sections)
        + '<p id="no-results" class="no-results hidden">No modules match your search.</p>')
(OUT / "modules.html").write_text(page("Modules", body, "modules"), encoding="utf-8")
print("modules.html written")

# ---- index.html ----
cat_cards = "".join(
    f'<a class="card" href="modules.html#cat-{c}"><h3>{CAT_LABELS.get(c, c)}</h3>'
    f'<p>{len(DATA["categories"][c])} modules — {esc(CAT_INTRO.get(c, ""))}</p></a>'
    for c in CAT_ORDER if c in DATA["categories"])
index_body = f"""<h1>Ryause documentation</h1>
<p class="lead">Everything about the Ryause 1.8.9 client: every module and setting,
the Java script API, setup guides, and answers to common questions.</p>
<div class="cards">
  <a class="card" href="modules.html"><h3>Modules</h3><p>All {DATA["total"]} modules with their settings, grouped by category.</p></a>
  <a class="card" href="script-api.html"><h3>Script API</h3><p>Write your own Java modules: events, packets, rendering and helpers.</p></a>
  <a class="card" href="how-to.html"><h3>How-to guides</h3><p>Install, profiles, accounts, scripts, launcher, building from source.</p></a>
  <a class="card" href="faq.html"><h3>FAQ</h3><p>Crash fixes, bans, FPS, OptiFine and loading order.</p></a>
</div>
<h2>Browse by category</h2>
<div class="cards">{cat_cards}</div>
<h2>Quick start</h2>
<ol>
<li>Download the latest build (Release or Beta channel) — see the <a href="how-to.html#install">install guide</a>.</li>
<li>Drop the jar into <code>.minecraft/mods/</code> with Forge 1.8.9 (11.15.1.2318) and OptiFine.</li>
<li>Press <strong>Right Shift</strong> to open the ClickGUI; configure modules per category.</li>
<li>Optionally sign in on the <a href="https://skidderiumx.github.io/Ryause-Official-Site/">website</a> (Discord login) — the client itself works fully offline.</li>
</ol>
"""
(OUT / "index.html").write_text(page("Home", index_body, "index"), encoding="utf-8")
print("index.html written")
