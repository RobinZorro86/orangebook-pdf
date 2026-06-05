---
name: orangebook-pdf
description: |
  当用户要求「生成橙皮书/白皮书/蓝皮书 PDF」「MD转PDF」「排版美化」
  「做PDF报告」「PDF输出」「生成styled PDF」时必须使用本 Skill。
  支持三色书系，配色不同排版相同：
  - 橙皮书（--theme orange）：实操指南、操作手册
  - 白皮书（--theme white）：正式说明书、官方宣告、权威报告
  - 蓝皮书（--theme blue）：研究报告、行业报告、趋势性文件
  将 Markdown 文件转为专业排版的 PDF，支持封面页、目录页、正文、附录的完整排版。
trigger: |
  生成橙皮书 / 生成白皮书 / 生成蓝皮书 / MD转PDF / PDF排版 / PDF报告 / 
  橙皮书风格 / 白皮书风格 / 蓝皮书风格 / styled PDF / 白皮书PDF / 蓝皮书PDF / orangebook / 
  橙皮书生成 / 白皮书生成 / 蓝皮书生成 / 做PDF / 排版美化 / PDF输出
version: v1.5
author: Luffy
license: MIT
metadata:
  hermes:
    tags: [pdf, orangebook, whitepaper, bluebook, styling, weasyprint, productivity]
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

**仓库**：[RobinZorro86/orangebook-pdf](https://github.com/RobinZorro86/orangebook-pdf) (public, v1.0.1)

---

## When to Use

- ✅ 用户说「生成橙皮书/白皮书 PDF」
- ✅ 用户说「把这个 MD 排版成 PDF」
- ✅ 用户说「做一份 PDF 报告」
- ✅ 用户要求「美化」「排版」输出为 PDF
- ❌ 用户要的是 PPT/DOCX（用 pptx-generator 或 minimax-docx）
- ❌ 用户要的是纯 HTML 网页（不用本 Skill）

### 三色书系命名约定

| 类型 | 参数 | 定位 | 语气 | 主色 | 场景 |
|------|------|------|------|------|------|
| **橙皮书** | `--theme orange` | 从零到一的实操步骤教程 | 教程式、step-by-step、有代码有截图 | Burnt Orange #B94314 | 操作手册、实战指南 |
| **白皮书** | `--theme white` | 行业分析 + 数据论证 + 战略建议 | 正式、客观、数据驱动 | Charcoal + Gold #1A1A2E/#C5A55A | 官方宣告、权威报告 |
| **蓝皮书** | `--theme blue` | 研究报告 + 行业趋势 + 深度分析 | 学术、严谨、分析型 | Navy Blue #1B3A5C | 行业报告、趋势研究 |

**命名约定**：如果文档的核心价值是"手把手教你做"，叫**橙皮书**。如果核心价值是"行业洞察与数据"，叫**白皮书**。如果核心价值是"研究分析与趋势判断"，叫**蓝皮书**。

三者兼备时，按主要目的选择：
- 实操 > 洞察 > 研究 → 橙皮书
- 洞察 > 实操 > 研究 → 白皮书
- 研究 > 洞察 > 实操 → 蓝皮书

### 版本更新红线（V1→V2+）

橙皮书从 V1 升级到 V2+ 时，**必须去除所有个人/特定用户案例**，替换为来源文章中可复刻的通用案例。这是 Robin 的明确要求。

| 去除 | 替换为 |
|------|--------|
| 个人业务案例（"我在大阪做跨境电商"、"我的eBay商品"） | 来源文章中的通用案例（"做一个用药提醒App"、"建一个咖啡品牌官网"） |
| 个人偏好设定（"我喜欢日系风格"、"我的目标客户是日本女性"） | 通用偏好模板（"根据你的目标客户调整风格"） |
| 个人项目名称（"小AI迷探险记"、"跨境电商计算器"） | 来源文章中的公开项目名称（CodexGuide、用药提醒App） |

**操作流程**：
1. 读新入库文章，提取可复刻的通用案例和场景
2. 逐章扫描旧橙皮书，标记所有个人案例（搜索"我"、"我的"、个人项目名）
3. 用通用案例替换个人案例，确保任何读者都能直接复刻
4. 更新 frontmatter：`version` +1、`date` 更新、`tags` 补充新来源
5. 重新生成 PDF、验证封面署名、同步 gbrain

**已验证案例**：
- Pinterest 运营 → 橙皮书（实操手册，10章+路线图）
- Codex 入门 → 橙皮书（从零基础到自动化，8章+checklist）
- Codex 入门 V2 → 橙皮书（去除个人案例+3篇新文章通用案例，8章+checklist，33页）

**版本更新参考**：`references/version-update-patterns.md` — V1→V2 具体变更记录、个人案例去除清单、来源文章索引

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
  --theme orange \
  --badges "素材来源:4条推文+12篇指南,覆盖领域:SEO·Pin设计·内容策略·广告·AI自动化,适用版本:Pinterest 2026年5月,定位人群:零基础电商卖家" \
  --toc "第一章=为什么是Pinterest,第二章=从零开始,第三章=算法原理,第四章=SEO,第五章=Pin设计,第六章=内容策略,第七章=广告,第八章=数据分析,第九章=AI自动化,第十章=实战路线图" \
  --toc-appendix "A=术语速查表,B=图片尺寸,C=推荐阅读,D=参考来源"
```

**白皮书/蓝皮书示例**：
```bash
# 白皮书（正式说明/权威报告）
uv run python3 ~/.hermes/skills/productivity/orangebook-pdf/scripts/generate_orangebook.py \
  --input research/japan-future-2026-2036.md \
  --output research/日本国运2026-2036-白皮书.pdf \
  --title "Japan 2026-2036" \
  --subtitle "国运深度研究——白皮书" \
  --version "V1.0" \
  --date "2026年6月" \
  --theme white \
  --footer "日本国运白皮书" \
  --toc "第一章=政治维度,第二章=经济维度,第三章=科技维度,第四章=军事维度,第五章=外交维度,第六章=社会维度" \
  --toc-appendix "A=信息来源,B=假设验证矩阵,C=交叉验证,D=研究局限"

# 蓝皮书（研究报告/行业趋势）
uv run python3 ~/.hermes/skills/productivity/orangebook-pdf/scripts/generate_orangebook.py \
  --input research/ai-native-ecommerce-report.md \
  --output research/AI-Native电商蓝皮书2026.pdf \
  --title "AI-Native E-Commerce" \
  --subtitle "蓝皮书 2026——行业趋势与研究报告" \
  --version "V1.0" \
  --date "2026年6月" \
  --theme blue \
  --footer "AI-Native电商蓝皮书2026" \
  --toc "..." \
  --toc-appendix "..."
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
- **`--toc`：目录章节，逗号分隔的 key=title 对（⚠️ 必须传入，否则目录页空白！）**
- **`--toc-appendix`：目录附录，逗号分隔的 key=title 对（⚠️ 必须传入，否则附录不出现在目录！）**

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

三色书系使用相同的排版结构，仅配色不同：

| 令牌 | 橙皮书 (orange) | 白皮书 (white) | 蓝皮书 (blue) | 用途 |
|------|----------------|----------------|---------------|------|
| `--primary` | `#B94314` | `#1A1A2E` | `#1B3A5C` | 主色（标题/表头/强调） |
| `--primary-light` | `#F4A460` | `#C5A55A` | `#4A90D9` | 辅色（分隔线/列表标记） |
| `--primary-bg` | `#FFFAF5` | `#F9F8F5` | `#F0F5FA` | Callout 背景 |
| `--warning` | `#D32F2F` | `#B71C1C` | `#C62828` | 警告框左色 |
| `--warning-bg` | `#FFF5F5` | `#FFF5F5` | `#FFF5F5` | 警告框背景 |
| `--tip` | `#E6A817` | `#5D4037` | `#1565C0` | 技巧/数据框左色 |
| `--tip-bg` | `#FFFDF0` | `#EFEBE9` | `#E3F2FD` | 技巧/数据框背景 |
| `--text` | `#333` | `#2C2C2C` | `#333` | 正文颜色 |
| `--heading` | `#222` | `#1A1A2E` | `#1A1A2E` | 标题颜色 |

**Callout 标签差异**：
| 书系 | experience 标签 | warning 标签 | tip 标签 |
|------|----------------|-------------|---------|
| 橙皮书 | 🔑 核心洞察 | ⚠ 注意 | 💡 实战技巧 |
| 白皮书 | 🔑 核心结论 | ⚠ 重要警示 | 📋 关键数据 |
| 蓝皮书 | 🔑 核心发现 | ⚠ 风险提示 | 📊 数据洞察 |

CSS 文件：
- 橙皮书：`templates/orange-book-style.css`
- 白皮书：`templates/white-book-style.css`
- 蓝皮书：`templates/blue-book-style.css`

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

### 反例与黑名单（dim9）

以下情况和组合**禁止**使用本 Skill，会导致失败：

| 禁忌场景 | 错误表现 | 替代方案 |
|---------|---------|---------|
| 用户要求纯 HTML 网页 | 生成的不是 PDF | 直接输出 HTML，不用本 Skill |
| 用户要求 PPT/DOCX | 格式完全不对 | 用 pptx-generator 或 minimax-docx |
| 缺少 YAML frontmatter | 封面元信息丢失 | 必须在源 MD 开头加 `---title:type:tags---` |
| 中文字体未安装 | 渲染为 □ 方块 | 必须安装 Noto Sans CJK SC |
| 表格列超过 6 列 | 表格溢出页面 | 分拆为两个小表 |
| 源文件含 personal case（V2+） | 违反版本更新红线 | 用通用案例替换所有"我/我的"内容 |
| 用 `weasyprint` 直接命令行 | CSS 样式不加载 | 必须用 `generate_orangebook.py` 脚本 |

### 已知失败模式（dim3）

| 失败场景 | 原因 | 检测方法 | 修复方案 |
|---------|------|---------|---------|
| `font not found` | 字体缓存未刷新 | `fc-list \| grep Noto` 无输出 | `fc-cache -f && fc-list \| grep Noto` |
| YAML frontmatter 未被去除 | 脚本未处理 `---` 开头 | PDF 开头出现 `---` | 确认源文件以 `---` 开头，脚本已处理 |
| Callout 不显示图标 | `::before` + emoji 不稳定 | 检查生成的 PDF | 内联注入 emoji 文字（脚本 `re.sub` 处理） |
| 封面布局错乱 | flex 布局在 WeasyPrint 中不完全支持 | 封面元素重叠 | 使用绝对定位 + padding 替代 |
| `weasyprint` 命令不存在 | venv 中未安装 | 命令行报错 | `uv pip install weasyprint markdown` |
| 中文渲染为 □ 方块 | 缺少 CJK 字体 | PDF 中文字显示为方块 | `~/.local/share/fonts/noto/` 下安装 Noto Sans CJK SC |
| CJK 语言污染（韩/俄/阿拉伯字符混入） | delegate_task 子 Agent 写 CJK 混合内容时，模型偶尔将日语助词替换为韩文/俄文/阿拉伯文同形字 | PDF 渲染正常但内容错误：`가능한`（韩）→`可能な`（日）、`연속`（韩）→`連続`（日）、`액`（韩）→`額`（日）、`البحث`（阿）→`検索`（日） | 生成后用 `grep -Pn '[\x{AC00}-\x{D7AF}\x{1100}-\x{11FF}\x{3130}-\x{318F}\x{0600}-\x{06FF}]' FILE.md` 全文扫描，逐条替换为正确日文/中文；或批量 Python 脚本替换已知误写模式 |
| **目录页空白** | `--toc` 和 `--toc-appendix` 参数未传入 | 目录页只有"目录"标题无条目 | **必须传入 `--toc` 和 `--toc-appendix`**。脚本不会自动从 MD 提取目录，这两个参数是生成目录的唯一来源。缺少任何一个，目录页就只有标题无内容 |

### dim4 检查点（Pipeline 决策分支）

| 检查点 | 条件 | ✅ 放行 | 🔴 STOP |
|-------|------|--------|--------|
| **Step 1 检查** | 源文件存在且有 YAML frontmatter | 继续 | 缺少 frontmatter → 先补充 |
| **Step 2 检查** | 字体已安装 | 继续 | `fc-list` 无 Noto → 先安装字体 |
| **Step 2 检查** | UV 环境可用 | 继续 | 无 uv → 先安装 uv |
| **Step 3 检查** | PDF 生成成功（非空文件） | 继续 | 文件为空 → 检查 WeasyPrint 错误 |
| **Step 4 检查** | 中文渲染正常（无 □ 方块） | 继续 | 有方块 → 检查字体安装 |
| **Step 4 检查** | 页数符合预期 | 继续 | 0 页或异常 → 检查 MD 格式 |
| **Step 4 检查** | CJK 语言无污染（无韩文/俄文/阿拉伯文误入） | 继续 | 有污染 → 逐条修正后重新渲染 |

> 🔴 **STOP 原则**：任何检查点失败都必须停止，修复后再继续。禁止跳过检查点直接交付有缺陷的 PDF。

---

## Verification Checklist

生成 PDF 后，逐项检查：

- [ ] 封面页：标题、副标题、元信息标签、**署名（Robin Z · Luffy AI Assistant）**完整显示
- [ ] 目录页：章节 + 附录条目完整列出（**如果目录页为空，说明 `--toc` 参数缺失，必须重新生成**）
- [ ] 中文渲染正常（无 □ 方块）
- [ ] CJK 语言无污染：`grep -Pn '[\x{AC00}-\x{D7AF}\x{1100}-\x{11FF}\x{3130}-\x{318F}\x{0600}-\x{06FF}]' INPUT.md` 返回 0 行（子 Agent 生成内容常见：韩文 가/능/한/연/속/액/마다 误入日文段落，阿拉伯文 البحث 误入）
- [ ] 表格：橙色表头 + 斑马纹显示正确
- [ ] Callout 盒子：三种类型（experience/warning/tip）样式正确
- [ ] 页脚：页码 + 文档名显示
- [ ] 章节分隔：橙色顶边框 + page-break 生效
- [ ] 链接正确断页，无大面积空白页

---

## Orangebook Project Workflow

从零到橙皮书 PDF 的端到端项目流程已固化为 `references/orangebook-project-workflow.md`，包含 Kanban swarm 设置、delegate 并行搜索、wiki 入库、内容综合、PDF 渲染、Git 推送的完整5步流程和常见坑。

**关键坑**：
- Kanban swarm 的 `--skill` 参数接受 skill 名称（如 `zorro-research`），不接受 toolset 名称（如 `web`、`search`），否则报错
- SearXNG 对 CJK 查询返回大量无关日文/中文本地结果，必须用英文精确查询 + MiniMax 交叉验证
- delegate_task 单个 worker 有 600s 超时限制，宽泛搜索任务容易超时丢失数据

### V1→V2 更新流水线（增量研究+重渲染）

当已有橙皮书 V1 需要深化内容时，不走完整项目流程，用增量更新：

```
V1 MD → 分析薄弱章节 → 3-5路并行搜索 → 新资料入库 wiki → 整合到 V1 MD → 重渲染 PDF → git push
```

**详细步骤**：

1. **分析薄弱章节**：读 V1 MD，标出数据不足、案例单薄、缺少实操细节的章节
2. **并行搜索**：`delegate_task` 3-5路 worker，每路聚焦1-2个章节的深化搜索
   - 英文数据 → `web_search`（SearXNG）
   - 中文资讯 → `mcp_MiniMax_web_search`
   - 推文/实时 → `x_search`
   - 深度内容 → `web_search` + `web_extract` 组合
3. **入库**：新资料存 `XX-第二轮深化研究资料.md`，不覆盖 V1 资料
4. **整合**：在 V1 MD 基础上增量编辑——加数据、加案例、加章节（如 BASE 对比）、加附录
5. **重渲染**：`generate_orangebook.py` 输出 `xxxV2.pdf`（文件名加版本号）
6. **推送**：`git add -A && git commit && git push`

**V2 增量内容清单**（珍珠宝石实战案例）：
- 新增完整章节（如 Shopify vs BASE）
- Akoya 珍珠分级体系表格（BASIC→天女）
- Akoya 产地分布数据（爱媛/长崎/三重）
- Product Schema JSON-LD 完整示例代码
- Core Web Vitals 三项指标 + 反面案例
- Google Shopping Feed 珠宝类目优化
- GEO 62% AI曝光率提升数据
- 多货币转化数据（Moonglow 案例）
- KOMOJU 日本支付网关配置
- 品牌溢价 3-5x 数据（Pearls.jp）

**避坑**：
- SearXNG 对 CJK 查询容易返回无关日文本地页面，英文精确查询效果好得多
- `delegate_task` 子 Agent 无法直接使用 `x_search`（需要 `search` toolset），但 `web_search` + `mcp_MiniMax_web_search` 通常足够
- V2 渲染时注意 `--badges` 参数更新素材来源数量
- **小版本增量更新（V2.0→V2.1）**：当用户提供新信息（如竞品平台功能更新），只修改受影响章节+版本号+1，用 `patch` 精确替换受影响段落，重渲染 PDF 输出新版文件名，Git 提交注明增量内容
- **基准数据会过期**：费率、功能对比、平台定位等硬数据随时间变化（如 BASE 2026年新推海外販売）。用户提到某平台时优先用 `browser_console` 或 `web_extract` 实时验证网页最新信息，不依赖搜索摘要中的旧数据
- **日中混合→纯中文翻译（V2→V2-zh）**：橙皮书常含大量日文电商术语。纯机翻+正则替换质量不达标（韩文/俄语混入、助词残留、语序不通），需要 delegate 子 Agent 逐段重写翻译。关键步骤：(a) 告知子 Agent 完整的 JP→CN 术语对照表（開設→开设、販売→销售 等50+条），(b) 要求零日文假名/韩文/俄语残留并用 python 验证，(c) 标题缩短≤15字，(d) 子 Agent 返回后做二次人工扫描修正日文汉字直译（枠→额度、検討→评估、月商→月销售额）、日式中点・→·，(e) `generate_orangebook.py` 渲染中文版用不同 `--output` 文件名（加 `-zh` 后缀）和中文版 `--subtitle`/`--toc`/`--badges`

---

## Version History

| 版本 | 日期 | 变化 |
|------|------|------|
| v1.0 | 2026-05-28 | 初始版本，基于 Pinterest 橙皮书生成经验固化 |
| v1.0.1 | 2026-05-28 | 新增 `--author` 参数（默认 `Robin Z · Luffy AI Assistant`）；封面署名统一；命名约定；GitHub 仓库 RobinZorro86/orangebook-pdf |
| v1.1 | 2026-05-30 | 新增 `references/orangebook-project-workflow.md`；补充 Kanban swarm 项目流程、delegate 搜索坑、CJK 搜索噪声经验 |
| v1.2 | 2026-05-30 | 新增小版本增量更新模式（V2.0→V2.1 patch 精确替换）和基准数据过期验证规则 |
| v1.3 | 2026-05-31 | 新增 CJK 语言污染检测：dim3 失败模式表+grep 扫描命令+dim4 检查点+Verification Checklist 条目。来源：BASE 橙皮书 V2 子 Agent 生成内容混入韩文/阿拉伯文字符，首次 PDF 渲染后视觉检查才发现 |
| v1.5 | 2026-06-02 | 新增三色书系主题系统：`--theme orange/white/blue`，白皮书（Charcoal+Gold）、蓝皮书（Navy Blue）。Python脚本新增 `--theme` 参数，CSS 新增 `white-book-style.css`/`blue-book-style.css`，SKILL 触发词和命名约定扩展为三色 |
| v1.6 | 2026-06-05 | **新增视觉审查流水线**：<br/>1. `pdf_review.py` — 8 项自动检查（标题截断/目录完整性/页脚/章节编号/CJK 污染/Mermaid/表格溢出/空章节）<br/>2. `pdf_autofix.py` — 2 类硬伤自动修复（章节号重复/L 层级冲突）<br/>3. `generate_orangebook.py` 集成 review 钩子——生成 PDF 后自动审查并输出报告<br/>**触发原因**：Robin 5/3 反馈"IG 报告 5 个结构问题（标题截断/目录空白/页脚错/章节冲突）都是生成后肉眼发现"，要求增加自动审查。 |