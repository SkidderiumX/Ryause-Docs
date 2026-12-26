# Ryause Docs

Minimal documentation site for the Ryause 1.8.9 client — generated from the
client's `modules.json` registry (116 modules, 900+ settings) plus hand-written
guides. No build step: plain HTML/CSS/JS, deployed via GitHub Pages.

- `index.html` — home + category index
- `modules.html` — every module and setting, grouped by category, live search
- `script-api.html` — the Java script API (events, packets, helpers)
- `how-to.html` — install, launcher, profiles, accounts, scripts, building
- `faq.html` — common problems and fixes
- `assets/docs.css` / `assets/docs.js` — minimalist dark theme + search filter

## Regenerating the module list

After changing modules in the client, regenerate `modules.html`:

```powershell
python tools\gen_docs.py   # reads ../../Ryause/src/main/resources/assets/clickgui/modules.json
```

(Lite modules that register settings in code — Scaffold delegates, Backtrack
modes, Animations Test — are annotated in the generator.)

## Local preview

```powershell
python -m http.server 4173
```

Then open <http://localhost:4173/>.
