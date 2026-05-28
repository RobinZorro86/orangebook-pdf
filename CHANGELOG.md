# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.0.1] - 2026-05-28

### Added
- `--author` parameter with default `Robin Z · Luffy AI Assistant` for cover page attribution
- Naming convention guide (白皮书 vs 橙皮书) in SKILL.md
- Verified Codex 橙皮书 generation (30 pages, 957KB)

### Fixed
- Cover page now includes author attribution line at bottom

## [1.0.0] - 2026-05-28

### Added
- Initial release
- Markdown → styled PDF pipeline using WeasyPrint
- Orange Book CSS theme (Burnt Orange #B94314 + Noto Sans CJK SC)
- Parameterized generation script (`generate_orangebook.py`)
- Cover page with title, subtitle, badges, and author attribution
- Table of contents page generation
- Three callout styles: 🔑 experience, ⚠ warning, 💡 tip
- Tables with orange header + zebra striping
- Key takeaway highlight boxes
- Chapter dividers with orange top border + page break
- Page footer with page number and document title
- Verified with Pinterest 橙皮书 (31 pages, 878KB)
- Hermes Agent Skill integration