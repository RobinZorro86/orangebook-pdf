#!/usr/bin/env python3
"""pdf_review.py — 橙皮书 PDF 视觉/排版自动审查

Robin 5/3 反馈：橙皮书生成后应该有自动审查环节。检查项：

8 项硬性检查（fail = 🔴 阻断，warn = 🟡 提示）：
 1. 标题截断检测（封面/章节标题字符数异常）
 2. 目录页完整性（--toc 是否正确传递，章节是否齐全）
 3. 页脚书名正确（是否使用完整 basename 而非 "橙皮书"）
 4. 章节编号冲突（同 L 层级重复 / 同数字重复）
 5. CJK 语言污染（韩/俄/阿拉伯字符误入）
 6. Mermaid 代码块渲染（是否被当文本显示）
 7. 表格溢出（6+ 列宽可能溢出页面）
 8. 章节空内容（"## N. xxx" 后无内容）

输出 JSON 报告 + 控制台表格。

依赖：pymupdf（fitz）
"""
import argparse
import json
import re
import sys
from dataclasses import dataclass, field, asdict
from pathlib import Path
from typing import Optional

try:
    import fitz
except ImportError:
    print("❌ 缺少 pymupdf：pip install pymupdf", file=sys.stderr)
    sys.exit(2)


@dataclass
class Issue:
    severity: str  # "error" | "warn" | "info"
    code: str
    message: str
    fix_suggestion: Optional[str] = None
    location: Optional[str] = None  # page N / line N / chapter N


@dataclass
class ReviewReport:
    pdf_path: str
    page_count: int
    source_md: Optional[str] = None
    issues: list = field(default_factory=list)
    summary: dict = field(default_factory=dict)

    @property
    def has_errors(self) -> bool:
        return any(i.severity == "error" for i in self.issues)

    @property
    def has_warnings(self) -> bool:
        return any(i.severity == "warn" for i in self.issues)


# === 8 项检查函数 ===

def check_title_truncation(doc, args) -> list:
    """检查 1: 标题截断（封面/章节标题字符数异常）
    - 封面 title 字符数 > 30 提示
    - 章节标题截断（如 "..." 结尾、字符 < 2 视为异常）
    """
    issues = []
    if not doc or len(doc) == 0:
        return issues

    # 封面标题（取第 1 页前 500 字符）
    cover_text = doc[0].get_text()[:500]
    # 找英文大标题（通常 36pt + Burnt Orange 颜色，但文本提取看不到颜色，按长度判断）
    title_lines = [l.strip() for l in cover_text.split("\n") if l.strip()]
    for line in title_lines[:3]:
        # 英文大标题通常 < 25 字符，中文副标题 < 30 字符
        if len(line) > 30 and not re.search(r"[a-zA-Z]", line):
            issues.append(Issue(
                severity="warn",
                code="TITLE_TOO_LONG",
                message=f"封面标题疑似过长 ({len(line)} 字符): '{line[:50]}'",
                fix_suggestion="用 --subtitle 拆分中文长标题为副标题",
                location="page 1 (cover)",
            ))

    # 章节标题截断检查
    for page_idx in range(len(doc)):
        page_text = doc[page_idx].get_text()
        # 找疑似截断的标题（以 "..." 结尾或 "..." 模式）
        for line in page_text.split("\n"):
            line = line.strip()
            if line.endswith("...") or line.endswith("…") and len(line) > 5:
                issues.append(Issue(
                    severity="warn",
                    code="TITLE_TRUNCATED",
                    message=f"标题疑似被截断: '{line[:50]}'",
                    location=f"page {page_idx + 1}",
                ))
    return issues


def check_toc_completeness(doc, args) -> list:
    """检查 2: 目录页完整性
    - 目录页是否存在（通常在第 2 页）
    - 目录章节数 >= 3
    - 目录章节数与正文章节数是否一致
    """
    issues = []
    if len(doc) < 2:
        issues.append(Issue(
            severity="error",
            code="TOC_MISSING",
            message="PDF 只有 1 页或 0 页，目录页缺失",
            fix_suggestion="确认 --toc 参数已传递",
        ))
        return issues

    # 找目录页（包含"目录"两字的页）
    toc_pages = []
    for i in range(min(5, len(doc))):  # 目录在前 5 页
        text = doc[i].get_text()
        if "目录" in text and "§" in text:
            toc_pages.append(i)

    if not toc_pages:
        issues.append(Issue(
            severity="error",
            code="TOC_NOT_FOUND",
            message="前 5 页未发现目录（应有'目录'+'§N'模式）",
            fix_suggestion="确认 --toc 参数已传递；检查 toc-appendix 是否误占了所有目录行",
        ))
        return issues

    # 统计目录章节数
    toc_text = "\n".join(doc[i].get_text() for i in toc_pages)
    toc_entries = re.findall(r"§\s*\d+", toc_text)
    if len(toc_entries) < 3:
        issues.append(Issue(
            severity="warn",
            code="TOC_TOO_SHORT",
            message=f"目录只列出 {len(toc_entries)} 个章节（< 3）",
        ))

    # 对比正文章节数
    body_chapters = set()
    for i in range(len(doc)):
        text = doc[i].get_text()
        for m in re.finditer(r"^##\s+(\d+)\.", text, re.MULTILINE):
            body_chapters.add(m.group(1))
    toc_nums = set(re.findall(r"§\s*(\d+)", toc_text))

    missing = body_chapters - toc_nums
    if missing:
        issues.append(Issue(
            severity="warn",
            code="TOC_BODY_MISMATCH",
            message=f"正文有但目录缺的章节: §{', §'.join(sorted(missing, key=int))}",
            fix_suggestion="在 --toc 参数中补充缺失章节",
        ))

    return issues


def check_footer_correctness(doc, args) -> list:
    """检查 3: 页脚书名正确（不应是'橙皮书'3 字）
    - 抽样检查中间页的页脚
    """
    issues = []
    if len(doc) < 3:
        return issues

    sample_pages = [len(doc) // 4, len(doc) // 2, 3 * len(doc) // 4]
    for page_idx in sample_pages:
        text = doc[page_idx].get_text()
        lines = [l.strip() for l in text.split("\n") if l.strip()]
        if not lines:
            continue
        # 页脚是最后一行
        footer = lines[-1]
        if footer in ("橙皮书", "白皮书", "蓝皮书") and footer == "橙皮书":
            # 看是否真的是 footer 而非正文意外出现的"橙皮书"
            # 简单启发：footer 通常很短（< 30 字符）且与上面隔了 1-2 行
            if len(footer) <= 4:
                issues.append(Issue(
                    severity="warn",
                    code="FOOTER_DEFAULT",
                    message=f"页脚疑似用了默认值 '{footer}'（非完整书名）",
                    fix_suggestion="传 --footer '<basename>' 参数",
                    location=f"page {page_idx + 1}",
                ))
                break
    return issues


def check_chapter_numbering(doc, args) -> list:
    """检查 4: 章节编号冲突
    - 同 N 重复出现（## 3. xxx 出现 2 次）
    - 同 L 层级重复（## 2. L0 xxx 和 ## 5. L3 xxx 不算重复；但 ## 3. L1 和 ## 5. L3 都在 L1 就算）
    """
    issues = []
    chapters = {}  # num -> title
    l_levels = {}  # L0/L1/L2 -> [chapter_nums]
    for i in range(len(doc)):
        text = doc[i].get_text()
        for m in re.finditer(r"^##\s+(\d+)\.\s+(.+)$", text, re.MULTILINE):
            num, title = m.group(1), m.group(2).strip()
            if num in chapters:
                issues.append(Issue(
                    severity="error",
                    code="CHAP_NUM_DUPLICATE",
                    message=f"章节 §{num} 重复出现: '{chapters[num]}' 和 '{title[:30]}'",
                    fix_suggestion="修改其中一个章节号",
                    location=f"page {i + 1}",
                ))
            chapters[num] = title[:50]
            # 提取 L 层级
            l_match = re.search(r"\bL(\d+)\b", title)
            if l_match:
                l_key = f"L{l_match.group(1)}"
                l_levels.setdefault(l_key, []).append(num)

    # L 层级冲突
    for l_key, nums in l_levels.items():
        if len(nums) > 1:
            issues.append(Issue(
                severity="warn",
                code="L_LEVEL_CONFLICT",
                message=f"{l_key} 层级在多个章节出现: §{', §'.join(nums)}",
                fix_suggestion="检查是否需要重命名其中一个 L 层级",
            ))

    return issues


def check_cjk_contamination(doc, args) -> list:
    """检查 5: CJK 语言污染（韩/俄/阿拉伯字符误入）"""
    issues = []
    pattern = re.compile(r"[\uAC00-\uD7AF\u1100-\u11FF\u3130-\u318F\u0400-\u04FF\u0600-\u06FF]")
    for i in range(len(doc)):
        text = doc[i].get_text()
        for m in pattern.finditer(text):
            line_start = text.rfind("\n", 0, m.start()) + 1
            line_end = text.find("\n", m.end())
            line = text[line_start:line_end if line_end > 0 else len(text)]
            issues.append(Issue(
                severity="error",
                code="CJK_CONTAMINATION",
                message=f"检测到非中日汉字符: '{m.group()}' 在 '{line.strip()[:60]}'",
                fix_suggestion="替换为正确的中文/日文/英文字符",
                location=f"page {i + 1}",
            ))
    return issues


def check_mermaid_rendering(doc, args) -> list:
    """检查 6: Mermaid 代码块是否被当文本显示（应有 [graph/digraph/...] 后的图形渲染）
    - 简单检测：找 page 含 "graph TB" 等关键字是否被渲染
    - WeasyPrint 不支持 Mermaid，会显示原始代码——这是已知问题
    """
    issues = []
    for i in range(len(doc)):
        text = doc[i].get_text()
        if "graph TB" in text or "graph LR" in text or "```mermaid" in text:
            issues.append(Issue(
                severity="info",
                code="MERMAID_UNRENDERED",
                message="Mermaid 代码块未被渲染（WeasyPrint 不支持 Mermaid）",
                fix_suggestion="考虑用 mermaid-cli 预渲染为 SVG 再嵌入，或换用 ASCII art",
                location=f"page {i + 1}",
            ))
            break
    return issues


def check_table_overflow(doc, args) -> list:
    """检查 7: 表格溢出（6+ 列宽可能溢出页面）"""
    issues = []
    for i in range(len(doc)):
        text = doc[i].get_text()
        # 找疑似表格行（多 | 分隔）
        for line in text.split("\n"):
            pipe_count = line.count("|")
            if pipe_count >= 12:  # 6+ 列 = 12+ 个 |
                issues.append(Issue(
                    severity="warn",
                    code="TABLE_WIDE",
                    message=f"疑似宽表格 ({pipe_count - 1} 列): '{line.strip()[:80]}'",
                    fix_suggestion="拆分为两个小表或转置",
                    location=f"page {i + 1}",
                ))
                break
    return issues


def check_empty_chapters(source_md: Optional[Path]) -> list:
    """检查 8: 章节空内容（"## N. xxx" 后无内容直接接下一章）"""
    issues = []
    if not source_md or not source_md.exists():
        return issues
    text = source_md.read_text(encoding="utf-8")
    # 去 frontmatter
    text = re.sub(r"^---\n.*?\n---\n", "", text, count=1, flags=re.DOTALL)
    # 找所有 ## 标题及其行号
    lines = text.split("\n")
    chapter_starts = []
    for idx, line in enumerate(lines):
        if re.match(r"^##\s+\d+\.\s+", line):
            chapter_starts.append((idx, line.strip()))
    # 检查每个章节是否有内容（至少 3 行非空）
    for i, (start, title) in enumerate(chapter_starts):
        next_start = chapter_starts[i + 1][0] if i + 1 < len(chapter_starts) else len(lines)
        body_lines = [l for l in lines[start + 1:next_start] if l.strip() and not l.strip().startswith("#")]
        if len(body_lines) < 3:
            issues.append(Issue(
                severity="warn",
                code="CHAPTER_EMPTY",
                message=f"章节内容过少 ({len(body_lines)} 行): '{title[:50]}'",
                fix_suggestion="补充章节内容或删除空章节",
            ))
    return issues


# === 主入口 ===

def run_review(pdf_path: Path, source_md: Optional[Path] = None) -> ReviewReport:
    """运行全部 8 项检查，返回 Report"""
    doc = fitz.open(str(pdf_path))
    report = ReviewReport(
        pdf_path=str(pdf_path),
        page_count=len(doc),
        source_md=str(source_md) if source_md else None,
    )
    args = None
    # 顺序执行
    report.issues.extend(check_title_truncation(doc, args))
    report.issues.extend(check_toc_completeness(doc, args))
    report.issues.extend(check_footer_correctness(doc, args))
    report.issues.extend(check_chapter_numbering(doc, args))
    report.issues.extend(check_cjk_contamination(doc, args))
    report.issues.extend(check_mermaid_rendering(doc, args))
    report.issues.extend(check_table_overflow(doc, args))
    doc.close()
    report.issues.extend(check_empty_chapters(source_md))

    report.summary = {
        "total": len(report.issues),
        "errors": sum(1 for i in report.issues if i.severity == "error"),
        "warns": sum(1 for i in report.issues if i.severity == "warn"),
        "infos": sum(1 for i in report.issues if i.severity == "info"),
    }
    return report


def print_report(report: ReviewReport) -> None:
    """打印人类可读报告"""
    print(f"\n{'='*70}")
    print(f"📋 橙皮书 PDF 视觉审查报告")
    print(f"{'='*70}")
    print(f"PDF:    {report.pdf_path}")
    print(f"页数:   {report.page_count}")
    if report.source_md:
        print(f"源 MD:  {report.source_md}")
    print()
    print(f"🔴 错误: {report.summary.get('errors', 0)}")
    print(f"🟡 警告: {report.summary.get('warns', 0)}")
    print(f"🔵 信息: {report.summary.get('infos', 0)}")

    if not report.issues:
        print(f"\n✅ 全部检查通过！")
        return

    print(f"\n{'─'*70}")
    for issue in report.issues:
        icon = {"error": "🔴", "warn": "🟡", "info": "🔵"}[issue.severity]
        loc = f" [{issue.location}]" if issue.location else ""
        print(f"\n{icon} {issue.code}{loc}")
        print(f"   {issue.message}")
        if issue.fix_suggestion:
            print(f"   💡 建议: {issue.fix_suggestion}")

    print(f"\n{'='*70}")


def main():
    parser = argparse.ArgumentParser(description="橙皮书 PDF 视觉/排版自动审查")
    parser.add_argument("pdf", help="PDF 文件路径")
    parser.add_argument("--source-md", default=None, help="源 MD 文件（用于检查空章节）")
    parser.add_argument("--json", action="store_true", help="输出 JSON 格式")
    parser.add_argument("--strict", action="store_true", help="严格模式：error 退出码 1")
    args = parser.parse_args()

    pdf_path = Path(args.pdf)
    if not pdf_path.exists():
        print(f"❌ PDF 不存在: {args.pdf}", file=sys.stderr)
        sys.exit(2)

    source_md = Path(args.source_md) if args.source_md else None
    report = run_review(pdf_path, source_md)

    if args.json:
        print(json.dumps(asdict(report), ensure_ascii=False, indent=2))
    else:
        print_report(report)

    if args.strict and report.has_errors:
        sys.exit(1)


if __name__ == "__main__":
    main()
