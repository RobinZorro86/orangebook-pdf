# Orangebook Project Workflow

> Session-proven pattern for producing an orangebook from a topic research brief.
> Validated 2026-05-30 with pearl/gemstone Shopify orangebook.

## Overall Flow

```
Phase 0: Kanban setup (swarm graph: workers → verifier → synthesizer)
Phase 1: Parallel delegate (3 workers, web+search toolsets)
Phase 2: Wiki ingest (write research files to ~/wiki/<topic>/)
Phase 3: Synthesize (parent agent reads all files, writes single MD)
Phase 4: Render (generate_orangebook.py → PDF → validate → deliver)
Phase 5: Git push wiki + PDF to GitHub
```

## Phase 0: Kanban Swarm

```bash
hermes kanban boards create <slug> --name "<Name>" --icon "💎" --color "#B94314" --switch
hermes kanban swarm "goal" \
  --worker "default:Topic A research" \
  --worker "default:Topic B research" \
  --worker "default:Topic C research" \
  --verifier "default:Verify and ingest" \
  --synthesizer "default:Synthesize orangebook"
```

Note: worker `--skill` field takes skill NAMES (e.g. `zorro-research`), NOT toolset names (`web`, `search`). Toolsets are set in the assignee profile config. Putting toolset names there causes a config error.

## Phase 1: Delegate Search

Use `delegate_task` with `tasks` array (≤3 parallel). Each task should specify:
- Clear research scope with 3-5 sub-directions
- Minimum URL count per direction
- Cross-validation strategy (e.g., web_search + mcp_MiniMax_web_search)
- Output format: categorized URL list + 2-3 sentence summaries

**Pitfall**: Some search queries return irrelevant results (especially SearXNG for CJK-heavy queries). Always cross-validate with mcp_MiniMax_web_search or x_search. When generic queries fail, narrow to specific brand names or English-specific phrases.

**Pitfall**: Agent timeout (600s) is common for broad research tasks. If a worker times out, its collected data is lost. Mitigation: keep tasks focused (5-8 sub-queries max), or handle partial data from the summary.

## Phase 2: Wiki Ingest

Write research files to `~/wiki/<category>/<project-name>/`:
- `01-<topic-A>.md` — first research direction
- `02-<topic-B>.md` — second research direction
- `03-<topic-C>.md` — third research direction

Each file should have YAML frontmatter with `title`, `type: research`, `tags`, `date`.

## Phase 3: Synthesize

Read all research files, then write a single MD file combining:
- YAML frontmatter (`title`, `type: 橙皮书`, `tags`, `version`, `date`)
- 6-10 chapters with `## 第X章` format
- 2-4 appendices with `## 附录A/B/C/D` format
- Callout blocks: `> **核心洞察**`, `> **注意**`, `> 💡`
- Tables for structured data

**Key principle**: The orangebook should be a complete standalone guide. Each chapter must have actionable advice, not just data dumps. Include checklist-style roadmaps (Chapter 7: 90-day plan with week-by-week items).

## Phase 4: Render

```bash
cd ~/wiki
uv run python3 ~/.hermes/skills/productivity/orangebook-pdf/scripts/generate_orangebook.py \
  --input "<path>/<name>.md" \
  --output "<path>/<name>.pdf" \
  --title "<English Title>" \
  --subtitle "橙皮书 2026——<Chinese subtitle>" \
  --version "V1.0" \
  --date "2026年5月" \
  --footer "<name>" \
  --badges "<badges>" \
  --toc "<chapters>" \
  --toc-appendix "<appendices>"
```

Validate: check page count, cover page, Chinese rendering, tables, callout boxes.

## Phase 5: Git Push

```bash
cd ~/wiki
git add -A
git commit -m "feat: <topic> 橙皮书V1.0 — <summary>"
git push
```

## Common Pitfalls

| Pitfall | Impact | Fix |
|---------|--------|-----|
| Worker timeout (600s) | Data from timed-out worker lost | Keep tasks focused; handle with manual supplement search |
| SearXNG CJK noise | Japanese/Chinese search queries return irrelevant local results | Use English-specific queries; cross-validate with MiniMax |
| Kanban swarm `--skill` vs `--toolset` | Error if you pass toolset names as skills | Skills = named skill bundles; toolsets go in profile config |
| PDF over 6-column tables | Tables overflow page | Split into two smaller tables |