# 📚 orangebook-pdf

**Markdown → 橙皮书/白皮书/蓝皮书 三色书系 PDF 生成器**

仿花叔「AI编程橙皮书」系列风格（Codex / Claude Code / Gemma4）定义的橙皮书排版，外加 2026-06 扩展的白皮书和蓝皮书主题。

[![Version](https://img.shields.io/badge/version-v1.5-blue)](./SKILL.md)
[![License](https://img.shields.io/badge/license-MIT-green)](https://github.com/RobinZorro86/orangebook-pdf)
[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue)](https://www.python.org)
[![WeasyPrint](https://img.shields.io/badge/weasyprint-68.1-green)](https://weasyprint.org)

---

## 🎨 三色书系

| 主题 | 适用 | 主色 | 触发命令 |
|------|------|------|---------|
| 🟧 **橙皮书** (orange) | 实操指南 / 操作手册 / 教程 | Burnt Orange `#B94314` | `--theme orange` |
| ⬜ **白皮书** (white) | 正式说明 / 官方宣告 / 权威报告 | Charcoal + Gold `#1A1A2E` / `#C5A55A` | `--theme white` |
| 🟦 **蓝皮书** (blue) | 研究报告 / 行业趋势 / 深度分析 | Navy Blue `#1B3A5C` | `--theme blue` |

三色书系**共享排版结构**，仅配色不同。同一份 MD 文件可一键切换主题输出不同书系。

---

## ✨ 特性

- **三色主题** — orange / white / blue，每色系独立 CSS
- **封面页** — 大标题 + 副标题 + 元信息 badge + 署名
- **目录页** — 章节 + 附录条目（必须传 `--toc` 参数）
- **正文排版** — 章节顶边框 + 三种 Callout（🔑/⚠/💡）+ 斑马纹表格
- **CJK 友好** — Noto Sans CJK SC 字体栈 + 1.75 行距 + 两端对齐
- **CJK 语言污染检测** — 实战教训：`/references/cjk-contamination-patterns.md`
- **V1→V2 升级流水线** — 去除个人案例+补通用案例：`/references/v1-to-v2-update-pattern.md`

---

## 🚀 快速开始

### 安装

```bash
pip install weasyprint markdown

# Noto Sans CJK SC 字体
mkdir -p ~/.local/share/fonts/noto
# 下载 OTF 文件到上述目录
fc-cache -f
```

### 蓝皮书示例（2026-06 新增）

```bash
python scripts/generate_orangebook.py \
  --input research/cold-war-comparison-china-scenario.md \
  --output "中美新冷战蓝皮书2026.pdf" \
  --title "US-China Cold War" \
  --subtitle "蓝皮书 2026——美苏冷战对比·中美结局推演" \
  --theme blue \
  --version "V1.0" \
  --date "2026年6月" \
  --footer "中美新冷战蓝皮书2026" \
  --badges "研究方法:MECE+H+D+7S+五力+金字塔,搜索引擎:SearXNG+MiniMax+xAI+Tavily" \
  --toc "第一章=核心发现,第二章=详细分析,第三章=假设验证,第四章=三种结局" \
  --toc-appendix "A=信息来源,B=研究局限"
```

---

## 📝 Markdown 约定

| 写法 | 触发样式 |
|------|---------|
| `> **核心洞察**：...` | 🔑 橙色 Callout（蓝皮书：🔑 核心发现） |
| `> **注意**：...` | ⚠ 红色 Callout（蓝皮书：⚠ 风险提示） |
| `> 💡 ...` | 💡 黄色 Callout（蓝皮书：📊 数据洞察） |
| `---` | 主题色渐变分隔线 |
| 标准表格 | 主题色表头 + 斑马纹 |

源文件需要 YAML frontmatter（`title`、`type`、`tags` 必填）。

---

## ⚠️ 已知陷阱

1. **目录页空白** — 必须传 `--toc` 和 `--toc-appendix` 参数
2. **CJK 渲染为 □** — 字体未安装
3. **CJK 语言污染** — 子Agent 生成内容混入韩文/俄文/阿拉伯文；用 `references/cjk-contamination-patterns.md` 中的 grep 命令扫描
4. **表格溢出页面** — 拆为 ≤6 列的小表
5. **V2 升级红线** — 替换所有"我/我的"个人案例为通用案例

---

## 📂 项目结构

```
orangebook-pdf/
├── SKILL.md                            # Skill 定义（v1.5）
├── README.md                           # 本文件
├── CHANGELOG.md
├── LICENSE
├── scripts/
│   └── generate_orangebook.py          # 主生成脚本（支持三色主题）
├── templates/
│   ├── orange-book-style.css           # 🟧 橙皮书
│   ├── white-book-style.css            # ⬜ 白皮书
│   └── blue-book-style.css             # 🟦 蓝皮书
└── references/
    ├── orangebook-project-workflow.md  # 端到端工作流
    ├── version-update-patterns.md      # V1→V2 升级模式
    ├── v1-to-v2-update-pattern.md      # 案例化升级步骤
    ├── jp-cn-terminology.md            # 日→中术语对照
    └── cjk-contamination-patterns.md  # CJK 污染检测与修复
```

---

## 📜 版本历史

| 版本 | 日期 | 变化 |
|------|------|------|
| **v1.5** | 2026-06-03 | **三色书系**（orange/white/blue）；新增 CJK 污染检测 + V1→V2 升级流水线 references |
| v1.0.1 | 2026-05-28 | 初始 GitHub 版本，橙皮书单一主题 |

---

## 📜 License

MIT
