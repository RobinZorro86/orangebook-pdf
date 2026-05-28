---
name: orangebook-pdf
description: |
  当用户要求「生成橙皮书PDF」「生成白皮书PDF」「MD转PDF」「排版美化」
  「做PDF报告」「PDF输出」「生成styled PDF」「橙皮书风格」时必须使用本 Skill。
  将 Markdown 白皮书/橙皮书文件转为专业排版的 PDF，仿花叔橙皮书风格。
  支持封面页、目录页、正文、附录的完整排版。不要因为任务简单就跳过本 Skill 自行处理。
trigger: |
  生成橙皮书 / 生成白皮书 / MD转PDF / PDF排版 / PDF报告 / 
  橙皮书风格 / styled PDF / 白皮书PDF / orangebook / 
  橙皮书生成 / 做PDF / 排版美化 / PDF输出
version: v1.0
author: Luffy
license: MIT
metadata:
  hermes:
    tags: [pdf, orangebook, whitepaper, styling, weasyprint, productivity]
    related_skills: [minimax-pdf, report-generate]
---

# Orangebook PDF — Markdown → 橙皮书风格 PDF 生成器

> **版本**：v1.0 | **维护者**：Luffy | **生效**：2026-05-28
> **核心洞察**：花叔的「AI编程橙皮书」系列（Codex/Claude Code/Gemma4等）定义了一种高效的中文技术白皮书排版风格——Burnt Orange 主色 + Noto Sans CJK SC 字体 + 极简留白 + 表格/Callout 盒子。本 Skill 将此风格固化为可复用的 PDF 生成流水线。

---

## Overview

将 Markdown 文件（白皮书/橙皮书）转为专业排版的 PDF，风格仿花叔橙皮书系列：
- 封面页：大标题 + 副标题 + 元信息标签（素材来源/覆盖领域/适用版本/定位人群）
- 目录页：章节 + 附录条目
- 正文：章节顶边框 + Callout 盒子 + 表格 + 关键洞察高亮
- 页脚：页码 + 文档名

**依赖**：Python 3.10+, WeasyPrint, markdown, Noto Sans CJK SC 字体

---

## When to Use

- ✅ 用户说「生成橙皮书/白皮书 PDF」
- ✅ 用户说「把这个 MD 排版成 PDF」
- ✅ 用户说「做一份 PDF 报告」
- ✅ 用户要求「美化」「排版」输出为 PDF
- ❌ 用户要的是 PPT/DOCX（用 pptx-generator 或 minimax-docx）
- ❌ 用户要的是纯 HTML 网页（不用本 Skill）

### 命名约定：白皮书 vs 橙皮书

Robin 明确说了区别（2026-05-28 对话）：

| 类型 | 定位 | 语气 |
|------|------|------|
| **白皮书** | 行业分析 + 数据论证 + 战略建议 | 正式、客观、数据驱动 |
| **橙皮书** | 从零到一的实操步骤教程 | 教程式、step-by-step、有代码有截图 |

**判断规则**：如果文档的核心价值是"手把手教你做"，叫**橙皮书**。如果核心价值是"行业洞察与数据"，叫**白皮书**。两者兼备时，优先叫橙皮书（Robin 偏好实操导向）。

已验证案例：
- Pinterest 运营 → 橙皮书（实操手册，10章+路线图）
- Codex 入门 → 橙皮书（从零基础到自动化，8章+checklist）

---

## Pipeline（5 步）

```
MD源文件 → 前处理 → MD→HTML → 封面/目录注入 → WeasyPrint PDF
```

### Step 1: 准备源文件

源文件是标准 Markdown，要求：
- 必须有 YAML frontmatter（`title`, `type`, `tags`）
- 用 `## 第X章` 表示章、`### X.Y` 表示节
- 用 `> **核心洞察**` / `> **注意**` / `> 💡` 标记 Callout 盒子
- 用标准 Markdown 表格
- 有附录用 `## 附录A/B/C/D`

### Step 2: 运行生成脚本

```bash
cd /home/um870/wiki  # 或项目目录
uv run python3 ~/.hermes/skills/productivity/orangebook-pdf/scripts/generate_orangebook.py \
  --input 副业/pinterest/pinterest-whitepaper.md \
  --output 副业/pinterest/Pinterest橙皮书2026.pdf \
  --title "Pinterest" \
  --subtitle "橙皮书 2026——从零到电商流量高手" \
  --version "V1.0" \
  --date "2026年5月" \
  --footer "Pinterest橙皮书2026" \
  --badges "素材来源:4条推文+12篇指南,覆盖领域:SEO·Pin设计·内容策略·广告·AI自动化,适用版本:Pinterest 2026年5月,定位人群:零基础电商卖家" \
  --toc "第一章=为什么是Pinterest,第二章=从零开始,第三章=算法原理,第四章=SEO,第五章=Pin设计,第六章=内容策略,第七章=广告,第八章=数据分析,第九章=AI自动化,第十章=实战路线图" \
  --toc-appendix "A=术语速查表,B=图片尺寸,C=推荐阅读,D=参考来源"
```

**关键参数**：
- `--input`：源 MD 文件路径（必须）
- `--output`：输出 PDF 路径（必须）
- `--title`：封面英文大标题（如 "Pinterest"）
- `--subtitle`：封面中文副标题
- `--version`：版本号（如 "V1.0"）
- `--date`：日期标签（如 "2026年5月"）
- `--footer`：页脚文字
- `--author`：封面署名（默认 `Robin Z · Luffy AI Assistant`）
- `--badges`：封面元信息，逗号分隔的 key:value 对
- `--toc`：目录章节，逗号分隔的 key=title 对
- `--toc-appendix`：目录附录，逗号分隔的 key=title 对

### Step 3: 验证 PDF

```bash
# 检查页数
python3 -c "import fitz; doc=fitz.open('OUTPUT.pdf'); print(f'Pages: {len(doc)}'); doc.close()"

# 渲染封面和内容页验视
python3 -c "
import fitz
doc = fitz.open('OUTPUT.pdf')
for i in [0, 1, 3, 10]:
    if i < len(doc):
        pix = doc[i].get_pixmap(dpi=150)
        pix.save(f'/tmp/orangebook-page-{i+1}.png')
        print(f'Saved page {i+1}')
doc.close()
"
```

### Step 4: 入库 wiki

```bash
# 更新 index.md 添加 PDF 引用
# gbrain 重新索引
gbrain import /path/to/dir/ --no-embed
gbrain embed --all --source wiki
```

### Step 5: 发送给用户

直接用 `MEDIA:/path/to/file.pdf` 发送。

---

## CSS 主题系统

CSS 文件位于 `templates/orange-book-style.css`，关键设计令牌：

| 令牌 | 值 | 用途 |
|------|-----|------|
| `--primary` | `#B94314` | Burnt Orange 主色 |
| `--primary-light` | `#F4A460` | 浅橙辅色 |
| `--primary-bg` | `#FFFAF5` | Callout 背景 |
| `--warning` | `#D32F2F` | 注意框左色 |
| `--warning-bg` | `#FFF5F5` | 注意框背景 |
| `--tip` | `#E6A817` | 技巧框左色 |
| `--tip-bg` | `#FFFDF0` | 技巧框背景 |
| `--text` | `#333` | 正文颜色 |
| `--heading` | `#222` | 标题颜色 |

### 封面页元素

- 顶部 8mm 橙色条 + 2mm 浅色副条
- 大标题 36pt Bold Burnt Orange
- 中文副标题 28pt Bold #333
- 元信息标签用 `.cover-badge` 橙白胶囊
- 底部分隔线 + 署名（Robin Z · Luffy AI Assistant，通过 `--author` 参数可覆盖）

### 正文排版

- 章节 `h1`：22pt Bold + 2.5mm 橙色顶边框 + page-break-before
- 节 `h2`：14pt Bold #222
- 小节 `h3`：12pt Semi-bold #444
- 正文：10.5pt Noto Sans CJK SC, line-height 1.75
- 表格：橙色表头 + 斑马纹 + 无竖线
- Callout 盒子：三种（experience/warning/tip），左边框 + 浅色背景 + 图标前缀

---

## Markdown 约定

源 MD 中使用以下约定来触发样式：

| Markdown 写法 | 触发样式 |
|---------------|---------|
| `> **核心洞察**：...` | 橙色左边框 Callout + 🔑 前缀 |
| `> **注意**：...` | 红色左边框 Callout + ⚠ 前缀 |
| `> 💡 ...` | 黄色左边框 Callout + 💡 前缀 |
| `**用一句话总结**：...` | 橙色填充盒子 `.key-takeaway` |
| `---` | 橙色渐变分隔线 |
| 标准表格 | 橙色表头 + 斑马纹 |

---

## Common Pitfalls

| Pitfall | Why | Fix |
|---------|-----|-----|
| 中文渲染为 □ 方块 | 缺少 CJK 字体 | `~/.local/share/fonts/noto/` 下安装 Noto Sans CJK SC |
| WeasyPrint 报 `font not found` | 字体缓存未刷新 | `fc-cache -f && fc-list \| grep Noto` |
| 表格溢出页面 | 表格列太多 | 缩短表头或分拆为两个小表 |
| 封面布局错乱 | flex 布局在 WeasyPrint 中不完全支持 | 使用绝对定位 + padding 替代 |
| YAML frontmatter 未被去除 | 脚本没处理 `---` 开头 | 脚本已处理，确认源文件以 `---` 开头 |
| Callout 不显示图标 | CSS `::before` + emoji 在 WeasyPrint 中不稳定 | 内联注入 emoji 文字（脚本 `re.sub` 处理） |
| `weasyprint` 命令不存在 | venv 中未安装 | `uv pip install weasyprint markdown` |

---

## Verification Checklist

生成 PDF 后，逐项检查：

- [ ] 封面页：标题、副标题、元信息标签、**署名（Robin Z · Luffy AI Assistant）**完整显示
- [ ] 目录页：章节 + 附录条目完整列出
- [ ] 中文渲染正常（无 □ 方块）
- [ ] 表格：橙色表头 + 斑马纹显示正确
- [ ] Callout 盒子：三种类型（experience/warning/tip）样式正确
- [ ] 页脚：页码 + 文档名显示
- [ ] 章节分隔：橙色顶边框 + page-break 生效
- [ ] 链接正确断页，无大面积空白页

---

## Version History

| 版本 | 日期 | 变化 |
|------|------|------|
| v1.0 | 2026-05-28 | 初始版本，基于 Pinterest 橙皮书生成经验固化 |
| v1.1 | 2026-05-28 | 新增命名约定（白皮书 vs 橙皮书判断规则）；验证 Codex 橙皮书生成通过（30页，957KB） |