#!/usr/bin/env python3
"""Orange Book PDF Generator — Markdown → 橙皮书风格 PDF

Usage:
    python generate_orangebook.py \
        --input source.md \
        --output output.pdf \
        --title "Pinterest" \
        --subtitle "橙皮书 2026——从零到电商流量高手" \
        --version "V1.0" \
        --date "2026年5月" \
        --footer "Pinterest橙皮书2026" \
        --badges "素材来源:4条推文+12篇指南,覆盖领域:SEO·Pin设计" \
        --toc "第一章=为什么是Pinterest,第二章=从零开始" \
        --toc-appendix "A=术语速查表,B=图片尺寸"

Dependencies:
    pip install weasyprint markdown
    Font: Noto Sans CJK SC (installed at ~/.local/share/fonts/noto/)
"""

import argparse
import re
import sys
from pathlib import Path

import markdown


def parse_args():
    p = argparse.ArgumentParser(description="Generate Orange Book PDF from Markdown")
    p.add_argument("--input", required=True, help="Source Markdown file path")
    p.add_argument("--output", required=True, help="Output PDF file path")
    p.add_argument("--title", default="Orange Book", help="Cover English title")
    p.add_argument("--subtitle", default="", help="Cover Chinese subtitle")
    p.add_argument("--version", default="V1.0", help="Version label")
    p.add_argument("--date", default="", help="Date label (e.g. 2026年5月)")
    p.add_argument("--footer", default="橙皮书", help="Footer text")
    p.add_argument("--theme", default="orange", choices=["orange", "white", "blue"],
                    help="Book theme: orange=实操手册, white=正式说明/权威报告, blue=研究报告/行业趋势")
    p.add_argument("--css", default=None, help="Custom CSS file path (default: bundled)")
    p.add_argument("--author", default="Robin Z · Luffy AI Assistant", help="Cover author line")
    p.add_argument("--badges", default="", help="Cover badges, comma-separated key:value pairs")
    p.add_argument("--toc", default="", help="TOC chapters, comma-separated key=title pairs")
    p.add_argument("--toc-appendix", default="", help="TOC appendix, comma-separated key=title pairs")
    return p.parse_args()


def strip_frontmatter(text: str) -> str:
    """Remove YAML frontmatter from Markdown."""
    if text.startswith("---"):
        parts = text.split("---", 2)
        if len(parts) >= 3:
            return parts[2].strip()
    return text


def preprocess_markdown(text: str) -> str:
    """Pre-process Markdown for better PDF output."""
    # Add chapter dividers before ## headings
    text = re.sub(r"^## ", "\n\n---\n\n## ", text, flags=re.MULTILINE)

    # Convert special blockquote prefixes to callout markers
    text = re.sub(r"^>\s*\*\*核心洞察\*\*[：:]\s*", "> [!EXPERIENCE] ", text, flags=re.MULTILINE)
    text = re.sub(r"^>\s*\*\*注意\*\*[：:]\s*", "> [!WARNING] ", text, flags=re.MULTILINE)
    text = re.sub(r"^>\s*💡\s*", "> [!TIP] ", text, flags=re.MULTILINE)

    return text


def convert_md_to_html(text: str) -> str:
    """Convert Markdown to HTML with extensions."""
    md = markdown.Markdown(
        extensions=["tables", "fenced_code", "attr_list", "md_in_html", "toc"],
        extension_configs={"toc": {"title": "目录"}},
    )
    return md.convert(text)


def postprocess_html(html: str) -> str:
    """Post-process HTML for better styling."""
    # Add sec-num class to chapter headers
    html = re.sub(
        r"<h2>(第[一二三四五六七八九十]+章[：:])",
        r'<h2><span class="sec-num">\1</span>',
        html,
    )
    # Add sec-num to appendix headers
    html = re.sub(
        r"<h[23]>(附录[A-D])",
        r'<h2 class="appendix-section"><span class="sec-num">\1</span>',
        html,
    )

    # Style blockquote callouts
    for marker, cls in [
        ("[!EXPERIENCE]", "experience"),
        ("[!WARNING]", "warning"),
        ("[!TIP]", "tip"),
    ]:
        html = html.replace(f"<blockquote>\n<p>{marker}", f'<blockquote class="{cls}"><p>')
        html = html.replace(f"<blockquote>\n{marker}", f'<blockquote class="{cls}">')

    # Style key takeaway paragraphs
    html = re.sub(
        r"<p><strong>用一句话总结[：:]</strong>(.*?)</p>",
        r'<div class="key-takeaway"><strong>💡 用一句话总结：</strong>\1</div>',
        html,
    )

    return html


def build_cover(args) -> str:
    """Build cover page HTML with theme-aware subtitle."""
    theme_meta = {
        "orange": ("橙皮书系列 · 实操手册", "橙皮书"),
        "white": ("白皮书 · 正式说明", "白皮书"),
        "blue": ("蓝皮书 · 研究报告", "蓝皮书"),
    }
    book_label, book_type = theme_meta.get(args.theme, theme_meta["orange"])

    badges_html = ""
    if args.badges:
        for badge in args.badges.split(","):
            if ":" in badge:
                key, value = badge.split(":", 1)
                badges_html += f'<span class="cover-badge">{key.strip()}</span> {value.strip()}<br/>\n'
            else:
                badges_html += f'<span class="cover-badge">{badge.strip()}</span><br/>\n'

    date_label = f"{args.date} · {args.version}" if args.date else args.version

    return f"""
<div class="cover-page">
    <div class="cover-meta">{date_label}</div>
    <div class="cover-title-en">{args.title}</div>
    <div class="cover-title-zh">{args.subtitle.replace('——', '<br/>——')}</div>
    <div class="cover-subtitle">
        {book_label}
    </div>
    <div class="cover-specs">
        {badges_html}
        <br/>{args.author}
    </div>
</div>
"""


def build_toc(args) -> str:
    """Build table of contents HTML."""
    toc_html = '<div class="toc-page">\n<h2>目录</h2>\n<ul>'

    if args.toc:
        for item in args.toc.split(","):
            if "=" in item:
                num, title = item.split("=", 1)
                toc_html += f'<li class="chapter"><span class="sec-num">{num.strip()}</span> {title.strip()}</li>\n'

    if args.toc_appendix:
        for item in args.toc_appendix.split(","):
            if "=" in item:
                letter, title = item.split("=", 1)
                toc_html += f'<li class="appendix"><span class="sec-num">附录{letter.strip()}</span> {title.strip()}</li>\n'

    toc_html += "</ul>\n</div>"
    return toc_html


def load_css(custom_path: str = None, theme: str = "orange") -> str:
    """Load CSS stylesheet. Use custom path or bundled theme default."""
    if custom_path:
        return Path(custom_path).read_text(encoding="utf-8")

    # Use theme-specific CSS
    theme_css = {
        "orange": "orange-book-style.css",
        "white": "white-book-style.css",
        "blue": "blue-book-style.css",
    }
    css_file = theme_css.get(theme, "orange-book-style.css")
    bundled = Path(__file__).parent.parent / "templates" / css_file
    if bundled.exists():
        return bundled.read_text(encoding="utf-8")

    raise FileNotFoundError(f"CSS not found at {bundled}. Use --css to specify custom path.")


def main():
    args = parse_args()

    # Read source
    src_path = Path(args.input)
    if not src_path.exists():
        print(f"Error: Source file not found: {src_path}", file=sys.stderr)
        sys.exit(1)

    raw = src_path.read_text(encoding="utf-8")
    raw = strip_frontmatter(raw)
    raw = preprocess_markdown(raw)

    # Convert MD → HTML
    body_html = convert_md_to_html(raw)
    body_html = postprocess_html(body_html)

    # Build cover + TOC
    cover_html = build_cover(args)
    toc_html = build_toc(args)

    # Load CSS and inject footer
    css_content = load_css(args.css, args.theme)
    # Determine book type label for footer
    theme_footer = {"orange": "橙皮书", "white": "白皮书", "blue": "蓝皮书"}.get(args.theme, "橙皮书")
    footer_text = args.footer if args.footer != "橙皮书" else theme_footer
    # Replace all book-type CSS footer placeholders with actual footer text
    for placeholder in ["橙皮书", "白皮书", "蓝皮书"]:
        css_content = css_content.replace(f'content: "{placeholder}";', f'content: "{footer_text}";')

    # Assemble
    full_html = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<style>
{css_content}
</style>
</head>
<body>
{cover_html}
{toc_html}
<div class="content">
{body_html}
</div>
</body>
</html>
"""

    # Write intermediate HTML for debugging
    html_path = src_path.with_suffix(".styled.html")
    html_path.write_text(full_html, encoding="utf-8")
    print(f"Written styled HTML: {html_path} ({len(full_html)} chars)")

    # Generate PDF
    from weasyprint import HTML

    out_path = Path(args.output)
    out_path.parent.mkdir(parents=True, exist_ok=True)

    html_doc = HTML(string=full_html)
    html_doc.write_pdf(str(out_path))
    print(f"Written PDF: {out_path} ({out_path.stat().st_size / 1024:.0f} KB)")

    # Quick verification
    try:
        import fitz
        doc = fitz.open(str(out_path))
        print(f"Pages: {len(doc)}")
        doc.close()
    except ImportError:
        print("(Install PyMuPDF for page count verification)")

    # === v0.2 视觉审查钩子（Robin 5/3）===
    try:
        import sys
        sys.path.insert(0, str(Path(__file__).parent))
        from pdf_review import run_review, print_report
        review = run_review(out_path, source_md=src_path)
        print()
        print_report(review)
        if review.has_errors:
            print(f"\n⚠️  PDF 有 {review.summary['errors']} 个硬伤，建议运行 pdf_autofix.py 修复源 MD 后重生成")
    except ImportError as e:
        print(f"(Skip review: {e})")


if __name__ == "__main__":
    main()