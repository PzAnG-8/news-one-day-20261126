# News in One Day — Daily News Front-Page Image Generator

**每日新闻头版图生成器**：用纯 Python（PIL）把一天的世界大事画成一张报纸头版图。

A small, dependency-light Python project that renders a newspaper-style
front-page image summarizing one day of world news — masthead, one hero
story, and a grid of story panels with hand-drawn vector icons — using
nothing but [Pillow](https://python-pillow.org/). No browser, no HTML
renderer, no image assets: every line, panel, and icon is drawn in code.

![Example front page, 26 November 2026](entry.png)

*The current example edition: Thursday 26 November 2026 — a Hong Kong
anniversary hero story plus six panels (Cairo, Bangkok, Indonesia,
Washington, North Korea, and a SpaceX satellite story).*

## Why

Daily news digests are usually walls of text. A front page is the opposite:
one glance tells you what mattered today, where it happened, and why.
This project explores generating that front page programmatically, so a
day's headlines can be shared as a single image on social feeds, chat
groups, or a daily briefing.

## Features (current)

- **Pure PIL rendering** — 1024×1024 PNG, drawn entirely with Pillow
  primitives; the only dependency is Pillow itself.
- **Newspaper layout** — serif masthead, red date line, a full-width hero
  panel, and a 2×3 grid of story panels.
- **Hand-drawn vector icons** — tanker, oil depot, mine, tariff, missile,
  satellite, and flame icons are small drawing functions, so new story
  types can add their own icon in a few lines.
- **Automatic text wrapping** — headlines and summaries wrap to panel
  width using measured text lengths.
- **Deterministic output** — same code, same image, every run; easy to
  diff and version.

## Quick start

Requirements: Python 3 and Pillow. The current edition uses DejaVu fonts
at the standard Linux paths (`/usr/share/fonts/truetype/dejavu/`).

```bash
git clone https://github.com/PzAnG-8/news-one-day-20261126.git
cd news-one-day-20261126
pip install Pillow
python3 build_image.py   # writes entry.png (1024×1024)
```

`main.py` is a small entry point that copies the generated `entry.png`
to an output directory (`/output` by default, overridable with the
`MAKEFUN_OUTPUT_DIR` environment variable).

## How it works

`build_image.py` is organized as small drawing helpers plus one layout
function:

- `panel(...)` draws a story card: place label, icon, wrapped headline,
  wrapped summary.
- `icon_*` functions draw each pictogram with polygons, ellipses, and
  lines — no external assets.
- `main()` composes the masthead, hero panel, and the six story panels,
  then saves `entry.png`.

To make a new edition today, edit the story data in `main()` (hero text
and the `panels` list of place / headline / summary / icon) and re-run
the script.

## Project status

Early stage, actively maintained. The project started as an entry for
the make.fun challenge "Sum up 26 November's world news in one image"
and is now being generalized from a single hard-coded edition into a
reusable daily generator. The current edition's stories are hard-coded
in `build_image.py`; that is the first thing on the roadmap below.

## Roadmap

- [ ] **Data-driven editions** — load stories from a JSON file
      (date, hero, panels) instead of hard-coding them in code.
- [ ] **CLI** — `python3 build_image.py --date 2026-12-25 --input stories.json --output front.png`.
- [ ] **Cross-platform fonts** — font discovery with fallbacks so it
      runs on Windows and macOS, not only Linux DejaVu paths.
- [ ] **More layouts** — portrait (1080×1440) for social feeds, and
      panel counts that adapt to the number of stories.
- [ ] **Icon library** — a growing set of story icons (weather, markets,
      sport, tech, disaster) with a simple registry.
- [ ] **Tests** — smoke tests that render an edition and check size,
      mode, and non-blank output.
- [ ] **Daily automation** — a scheduled workflow that builds and
      publishes one front page per day.

## Contributing

Issues and pull requests are welcome — especially new icons, layout
ideas, and font-handling fixes for other platforms. Please keep the
single-dependency rule: Pillow only.

## License

[MIT](LICENSE) © 2026 PzAnG-8
