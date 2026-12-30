import json, pathlib, re, collections

ROOT = pathlib.Path(r"C:\Users\dinhv\IdeaProjects\Ryause")
mods = json.loads((ROOT / "Ryause/src/main/resources/assets/clickgui/modules.json").read_text(encoding="utf-8"))
mods = [m for m in mods if m]

# lite module settings come from Java constructors, not modules.json.
LITE_SETTINGS = {
    "Scaffold": [],  # classic settings are in modules.json (shared entry); modern delegate settings:
    "Animations": [
        ("mode", "Mode", ["NONE", "1.7", "SMOOTH", "SPIN", "STAB", "SWONG", "WOOD", "SIGMA", "RHYS", "CHILL", "EXHIBITION", "KOMOREBI", "ALLAH", "ETB", "DORTWARE", "PLAIN", "AVATAR", "SWANG", "SWANK", "STYLES", "NUDGE", "PUNCH", "JIGSAW", "ROTATE", "LUCKY", "WIZZARD", "LENNOX", "SLIDE", "Stella", "Shred", "1.7B"]),
        ("toggle", "No rot effect", None), ("toggle", "No equip reset", None),
        ("slider", "Swing speed", None),
        ("group", "Offset settings", None), ("slider", "Offset X", None), ("slider", "Offset Y", None), ("slider", "Offset Z", None),
        ("group", "Scale settings", None), ("slider", "Scale X", None), ("slider", "Scale Y", None), ("slider", "Scale Z", None),
        ("group", "Rotation settings", None), ("slider", "Rotation X", None), ("slider", "Rotation Y", None), ("slider", "Rotation Z", None),
    ],
}

def clean_setting(s):
    out = {"type": s.get("t"), "name": s.get("name")}
    if s.get("t") == "mode":
        out["options"] = s.get("options") or []
    elif s.get("t") == "slider":
        out["default"] = s.get("value")
        out["range"] = [s.get("min"), s.get("max")]
        if s.get("suffix"): out["suffix"] = s["suffix"]
    elif s.get("t") == "toggle":
        out["default"] = bool(s.get("value"))
    return out

by_cat = collections.OrderedDict()
for m in mods:
    cat = m.get("category") or "other"
    settings = [clean_setting(s) for s in (m.get("settings") or [])]
    if m["name"] == "Scaffold":
        settings.append({"type": "note", "name": "Modern mode settings", "options": [
            "Mode (Telly, Keep Y, Multi-place, Click speed, Ice threshold, Debug, Rotation (fake))",
            "Toggles (Auto swap, Disable on jump potion, Keep Y on RMB, Telly on jump, Sneak>Enabled, Show block count, Silent swing, Spoof item, Sprint, Edit position)",
            "Sliders (Edge distance, Sneak delay — shown when Sneak is enabled)"]})
    if m["name"] == "Backtrack":
        settings += [
            {"type": "mode", "name": "Mode", "options": ["Blatant", "Normal", "HitSync"]},
            {"type": "group", "name": "By mode (each mode shows its own settings)"},
            {"type": "note", "name": "Blatant / HitSync", "options": ["Min delay, Max delay, Next backtrack delay, ESP color (Smart toggle)"]},
            {"type": "note", "name": "Normal", "options": ["Min Delay, Max Delay, Active Range, Maximum hurt time, Cooldown, Flush when hit, Indicator (Enabled, Color mode, Indicator color), Conditions (Left Click, Holding weapon)"]},
            {"type": "toggle", "name": "Flush on damage", "default": False},
            {"type": "toggle", "name": "IgnoreTeam", "default": True},
            {"type": "toggle", "name": "OnlyKillaura", "default": True},
        ]
    if m["name"] in LITE_SETTINGS and LITE_SETTINGS[m["name"]]:
        for t, n, opts in LITE_SETTINGS[m["name"]]:
            e = {"type": t, "name": n}
            if opts: e["options"] = opts
            settings.append(e)
    by_cat.setdefault(cat, []).append({
        "name": m["name"], "cls": m.get("cls"), "lite": bool(m.get("lite")),
        "settings": settings,
    })

total_settings = sum(len(m["settings"]) for v in by_cat.values() for m in v)
pathlib.Path(__file__).resolve().parent.joinpath("docs_modules.json").write_text(
    json.dumps({"categories": by_cat, "total": len(mods), "totalSettings": total_settings}, indent=1, ensure_ascii=False),
    encoding="utf-8")
print("modules:", len(mods), "settings:", total_settings)
for c, ms in by_cat.items():
    print(f"  {c}: {len(ms)}")
