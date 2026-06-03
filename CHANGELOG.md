# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.5.0] - 2026-06-03

### Added
- **三色书系**：`--theme orange|white|blue` 参数 + 三个独立 CSS 主题
  - 🟧 橙皮书：实操指南（B94314）
  - ⬜ 白皮书：正式报告（1A1A2E + C5A55A）
  - 🟦 蓝皮书：研究报告（1B3A5C）
- 蓝皮书专属 Callout 标签（🔑 核心发现 / ⚠ 风险提示 / 📊 数据洞察）
- 白皮书 Callout 标签（🔑 核心结论 / ⚠ 重要警示 / 📋 关键数据）
- references/cjk-contamination-patterns.md：CJK 语言污染检测与修复
- references/v1-to-v2-update-pattern.md：增量更新工作流
- references/orangebook-project-workflow.md：端到端项目流程
- references/jp-cn-terminology.md：日→中术语对照
- references/version-update-patterns.md：版本演进模式

### Changed
- README 重写：三色书系 + 快速开始 + 已知陷阱
- SKILL.md frontmatter: version v1.0 → v1.5
- SKILL.md §触发词扩展：橙皮书/白皮书/蓝皮书全覆盖

### Verified
- 中美新冷战蓝皮书实战验证（13 页 / 688KB / 0 CJK 污染）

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