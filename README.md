# 🟧 orangebook-pdf

**Markdown → 橙皮书风格 PDF 生成器**

将 Markdown 白皮书/实操手册转为专业排版的 PDF，仿花叔「AI编程橙皮书」系列风格（Codex / Claude Code / Gemma4）。

![Orange Book Style](https://img.shields.io/badge/style-orange%20book-B94314?style=flat-square) ![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue?style=flat-square) ![WeasyPrint](https://img.shields.io/badge/weasyprint-68.1-green?style=flat-square)

## ✨ 特性

- 🎨 **花叔橙皮书风格**：Burnt Orange 主色、Noto Sans CJK SC 字体、极简留白
- 📕 **封面页**：大标题 + 副标题 + 元信息标签 + 署名
- 📑 **目录页**：章节 + 附录条目自动生成
- 📝 **正文排版**：章节顶边框、Callout 盒子（💡/⚠/🔑）、斑马纹表格、关键洞察高亮
- 🦶 **页脚**：页码 + 文档名
- 🌏 **中文优先**：CJK 字体栈、1.75 行距、两端对齐

## 📸 效果预览

| 元素 | 效果 |
|------|------|
| 封面 | 8mm 橙色顶条 + 渐变底色 + badge 标签 |
| 目录 | 橙色编号 + 章节分隔线 |
| 章节 | 2.5mm 橙色顶边框 + 自动断页 |
| 表格 | Burnt Orange 表头 + 斑马纹 + 无竖线 |
| Callout | 三种风格（🔑 核心洞察 / ⚠ 注意 / 💡 实战技巧） |
| 代码块 | 深色底 (#2D2D2D) + 等宽字体 |

## 🚀 快速开始

### 依赖安装

```bash
# Python 包
pip install weasyprint markdown

# 中文字体（Ubuntu/Debian）
mkdir -p ~/.local/share/fonts/noto
# 下载 Noto Sans CJK SC（从 Google Fonts 或 GitHub releases）
# 推荐 OTF 静态版本：NotoSansCJKsc-Regular.otf, NotoSansCJKsc-Bold.otf
fc-cache -f

# 验证字体
fc-list | grep "Noto Sans" | head -5
```

### 基本用法

```bash
python scripts/generate_orangebook.py \
  --input your-whitepaper.md \
  --output output.pdf \
  --title "Your Topic" \
  --subtitle "橙皮书 2026——Your Subtitle" \
  --version "V1.0" \
  --date "2026年5月"
```

### 完整参数

| 参数 | 必须 | 说明 | 默认值 |
|------|------|------|--------|
| `--input` | ✅ | 源 Markdown 文件路径 | - |
| `--output` | ✅ | 输出 PDF 文件路径 | - |
| `--title` | ❌ | 封面英文大标题 | `"Orange Book"` |
| `--subtitle` | ❌ | 封面中文副标题 | `""` |
| `--version` | ❌ | 版本号 | `"V1.0"` |
| `--date` | ❌ | 日期标签 | `""` |
| `--footer` | ❌ | 页脚文字 | `"橙皮书"` |
| `--author` | ❌ | 封面署名 | `"Robin Z · Luffy AI Assistant"` |
| `--badges` | ❌ | 封面元信息，逗号分隔 key:value | `""` |
| `--toc` | ❌ | 目录章节，逗号分隔 key=title | `""` |
| `--toc-appendix` | ❌ | 目录附录，逗号分隔 key=title | `""` |
| `--css` | ❌ | 自定义 CSS 文件路径 | 内置主题 |

### 示例：生成 Pinterest 橙皮书

```bash
python scripts/generate_orangebook.py \
  --input pinterest-whitepaper.md \
  --output Pinterest橙皮书2026.pdf \
  --title "Pinterest" \
  --subtitle "橙皮书 2026——从零到电商流量高手" \
  --version "V1.0" \
  --date "2026年5月" \
  --footer "Pinterest橙皮书2026" \
  --author "Robin Z · Luffy AI Assistant" \
  --badges "定位人群:零基础电商卖家,覆盖领域:SEO·Pin设计·内容策略·广告·AI自动化" \
  --toc "第一章=为什么是Pinterest,第二章=从零开始,第三章=算法原理,第四章=SEO,第五章=Pin设计,第六章=内容策略,第七章=广告,第八章=数据分析,第九章=AI自动化,第十章=实战路线图" \
  --toc-appendix "A=术语速查表,B=图片尺寸,C=推荐阅读,D=参考来源"
```

## 📝 Markdown 约定

源 Markdown 中使用以下约定来触发特殊样式：

| Markdown 写法 | 触发样式 |
|---------------|---------|
| `> **核心洞察**：...` | 🔑 橙色左边框 Callout |
| `> **注意**：...` | ⚠ 红色左边框 Callout |
| `> 💡 ...` | 💡 黄色左边框 Callout |
| `**用一句话总结**：...` | 橙色填充重点盒子 |
| `---` | 橙色渐变分隔线 |
| 标准表格 | 橙色表头 + 斑马纹 |

源文件需要 YAML frontmatter（至少 `title` 和 `type`）。

## 🎨 CSS 主题

`templates/orange-book-style.css` 使用 CSS 变量，方便自定义：

```css
:root {
    --primary: #B94314;      /* Burnt Orange 主色 */
    --primary-light: #F4A460; /* 浅橙辅色 */
    --primary-bg: #FFFAF5;   /* Callout 背景 */
    --warning: #D32F2F;      /* 注意框色 */
    --tip: #E6A817;          /* 技巧框色 */
    --text: #333;            /* 正文色 */
    --heading: #222;         /* 标题色 */
}
```

修改这些变量即可创建不同色系的皮书风格（如蓝皮书 `--primary: #1A5276`、绿皮书 `--primary: #1E8449`）。

## 📂 项目结构

```
orangebook-pdf/
├── SKILL.md                    # Skill 定义（触发词、pipeline、pitfalls）
├── README.md                   # 本文件
├── scripts/
│   └── generate_orangebook.py  # 参数化生成脚本
└── templates/
    └── orange-book-style.css   # 橙皮书 CSS 主题
```

## 🔧 作为 Hermes Agent Skill 使用

本项目同时也是 [Hermes Agent](https://github.com/nousresearch/hermes-agent) 的 Skill：

1. 将项目克隆到 `~/.hermes/skills/productivity/orangebook-pdf/`
2. Skill 会自动被 Hermes 识别
3. 用户说「生成橙皮书PDF」或「MD转PDF」时自动触发

详细 Skill 定义见 `SKILL.md`。

## ⚠️ 已知限制

| 问题 | 原因 | 解决方案 |
|------|------|---------|
| 中文显示为 □ | 缺少 CJK 字体 | 安装 Noto Sans CJK SC 到 `~/.local/share/fonts/noto/` |
| 表格溢出页面 | 列太多 | 缩短表头或分拆为小表 |
| Cover flex 布局异常 | WeasyPrint 不完全支持 flex | 使用绝对定位 + padding（已处理） |
| Callout 图标不显示 | CSS `::before` + emoji 不稳定 | 脚本内联注入 emoji 文字（已处理） |

## 📜 License

MIT

## 🙏 致谢

- 花叔的「AI编程橙皮书」系列定义了这种高效的中文技术白皮书排版风格
- [WeasyPrint](https://weasyprint.org/) — 优秀的 HTML/CSS 到 PDF 渲染引擎
- [Noto Sans CJK SC](https://fonts.google.com/noto) — Google 出品的高质量 CJK 字体