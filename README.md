# AIC-Endfield

Factory layouts for the **AIC (Automated Industry Complex)** in *Arknights: Endfield* (patch 1.7, Asia server).
Goal: every item produced at once, everything unlocked at max, self-designed layouts, belts and pipes laid tile by tile.

> **Status: planning only. Nothing here has been tested in game.** Machine port sides, the Sub-PAC / Thermal Bank / conduit sizes and the Rebuilding Supply Port are assumptions (marked on every board).

## What is here

| Part | What it is |
|---|---|
| `aic/` | Python pipeline + C++ router: machine list per factory → placement and routing → rendered boards and `data.json` |
| `aic/*.out`, `aic/*.gap`, `aic/wcity_all.R.pkl` | Solved layouts (machine positions, belts, pipes). These are the real result: keep them |
| `aic/data.json` | Every factory's layout as plain data (machines, lines, bridges, pylons, blueprint cuts). Icons are not included |
| `viewer/tpl.html` | The **Line Viewer**: pick a line, trace start → end, switch layers, tick finished lines to hide them |
| `docs/UPDATING.md` | How to update after a game patch, step by step |
| `docs/DESIGN-NOTES.md` | Design rules, assumptions, numbers used, and things to check when designing |

## Factories (F1–F9)

| | Map | Site | Size | Makes |
|---|---|---|---|---|
| F1 | Valley IV | Core AIC | 70×70 | Buck Capsule [A], HC Valley Battery |
| F2 | Valley IV | Infra-Station | 40×40 | Buck Capsule, Ferrium Component |
| F3 | Valley IV | Reconstruction HQ | 40×40 | Buck Capsule, Amethyst Component |
| F4 | Valley IV | Refugee Camp | 40×40 | HC Valley Battery |
| F5 | Wuling | Sky King Flats | | Lucidolite Energy Brick (event) |
| F6 | Wuling | Cardiac Remediation | 50×50 | Yazhen Syringe [A], Liquid Xiranite |
| F7 | Wuling | Xiranflow | | Separator Core, Yazhen Syringe [C] |
| F8 | Wuling | Wuling City | 80×80 | Hetonite, Heavy Xiranite, both CuPKG items, SC Battery |
| F9 | Wuling | Old Dam | | Jincao Tea, SC Battery |

Rates and power per factory are on the boards and in `aic/flow.py` output.

## Quick start

```bash
cd aic
make cut                     # helper used to split boards into 50×50 blueprint blocks
python3 export.py            # layouts -> data.json (checks them with validate())
python3 build_viewer.py      # -> viewer/index.html (open it in a browser)
python3 all_boards.py        # boards for F5, F6, F8 -> aic/project/*.dc.html
```

Python 3.10+ with `pillow` is enough. The solver (`make`) is only needed to **re-route**, see `docs/UPDATING.md`.

## What is not in the repo (on purpose)

- **Item icons and game screenshots.** They are game art. The viewer and boards work without them; to get icons, put your own images in `aic/webicons/` (see `aic/icons_lib.py` for the file naming).
- **Recipe source.** Recipes come from the community `factorylib` data (read as text, never executed). Fetch it yourself and set `FACTORYLIB_MAIN`.
- Generated boards (`*.dc.html`), the built `viewer/index.html` and compiled binaries. They are rebuilt by the commands above.

## Sources

Community data, not official: factorylib (recipes, patch 1.7), game8 (Filling Unit recipes), yuanaruru.com endfield-wiki (arrays), plus in-game screenshots. Numbers marked "community" or "estimate" on the boards have not been confirmed in game.
