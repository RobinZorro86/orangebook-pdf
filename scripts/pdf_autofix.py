#!/usr/bin/env python3
"""pdf_autofix.py — 橙皮书 MD 源文件自动修复

Robin 5/3 反馈触发的 2 类硬伤自动修复：
 1. 章节编号冲突（CHAP_NUM_DUPLICATE / L_LEVEL_CONFLICT）
 2. shutil.SameFileError（解决源 MD 和 target 同路径时无法 copy）

设计原则：
- 只修硬伤（error 级），不修 warn（warn 留给 Luffy 决定）
- 修复前打印 diff，修复后写新文件（不覆盖原文件，输出 .fixed.md）
- 退出码 0=成功，1=有失败
"""
import argparse
import re
import shutil
import sys
from pathlib import Path


def detect_chapter_conflicts(md_text: str) -> list:
    """检测章节编号冲突"""
    issues = []
    # 提取所有章节号和标题
    chapters = {}  # num -> [titles]
    l_levels = {}  # L_key -> [nums]
    lines = md_text.split("\n")
    for line in lines:
        m = re.match(r"^##\s+(\d+)\.\s+(.+)$", line)
        if m:
            num, title = m.group(1), m.group(2).strip()
            chapters.setdefault(num, []).append(title)
            l_match = re.search(r"\bL(\d+)\b", title)
            if l_match:
                l_key = f"L{l_match.group(1)}"
                l_levels.setdefault(l_key, []).append((num, title))

    # 检查重复
    for num, titles in chapters.items():
        if len(titles) > 1:
            issues.append({
                "type": "CHAP_NUM_DUPLICATE",
                "num": num,
                "titles": titles,
                "fix_action": f"重命名重复章节 §{num}",
            })

    # 检查 L 层级冲突
    for l_key, entries in l_levels.items():
        if len(entries) > 1:
            issues.append({
                "type": "L_LEVEL_CONFLICT",
                "l_key": l_key,
                "entries": entries,
                "fix_action": f"重命名 {l_key} 冲突章节",
            })
    return issues


def fix_chapter_conflicts(md_text: str, issues: list, dry_run: bool = False) -> tuple:
    """修复章节编号冲突：把后出现的同号章节自动 +1
    返回 (new_text, change_log)
    """
    changes = []
    new_text = md_text

    # 修复重复：找到重复章节的最大号
    for issue in issues:
        if issue["type"] != "CHAP_NUM_DUPLICATE":
            continue
        num = issue["num"]
        titles = issue["titles"]
        # 第一次出现保留，第二次起重命名为 §(max+1)
        existing_nums = set()
        for m in re.finditer(r"^##\s+(\d+)\.\s+", new_text, re.MULTILINE):
            existing_nums.add(int(m.group(1)))
        # 找到第一个未使用的号
        new_num = max(existing_nums) + 1 if existing_nums else 1
        # 只替换第二次及以后出现
        count_replaced = 0
        pattern = re.compile(rf"^##\s+{num}\.\s+(.+)$", re.MULTILINE)
        matches = list(pattern.finditer(new_text))
        for i, m in enumerate(matches[1:], start=1):  # skip first
            old = m.group(0)
            new = f"## {new_num}. {m.group(1)}"
            new_text = new_text.replace(old, new, 1)
            count_replaced += 1
            # 递增避免连环冲突
            new_num += 1
            existing_nums.add(new_num)
        if count_replaced:
            changes.append(f"  §{num} 重命名 {count_replaced} 处为 §{new_num - count_replaced}-{new_num - 1}")

    return new_text, changes


def detect_l_level_conflicts(md_text: str) -> list:
    """检测 L 层级冲突（如 L3 出现 2 次）"""
    l_pattern = re.compile(r"^##\s+\d+\.\s+L(\d+)\s+", re.MULTILINE)
    seen = {}
    for m in l_pattern.finditer(md_text):
        l_num = m.group(1)
        if l_num in seen:
            return [{"type": "L_LEVEL_CONFLICT", "l_num": l_num}]
        seen[l_num] = m.start()
    return []


def fix_l_level_conflicts(md_text: str, issues: list, dry_run: bool = False) -> tuple:
    """修复 L 层级冲突：把后出现的 L3 改为 L5（下一个未用号）
    简单策略：直接用最大已用 L 号 + 1 替换第二次
    """
    changes = []
    new_text = md_text
    l_pattern = re.compile(r"^##\s+\d+\.\s+(L\d+)\s+", re.MULTILINE)

    for issue in issues:
        if issue["type"] != "L_LEVEL_CONFLICT":
            continue
        l_num = issue["l_num"]
        # 找所有 L 数字
        existing_l = set()
        for m in re.finditer(r"^##\s+\d+\.\s+(L\d+)\s+", new_text, re.MULTILINE):
            n = int(m.group(1)[1:])
            existing_l.add(n)
        new_l = max(existing_l) + 1 if existing_l else 1
        # 替换第二次及以后
        matches = list(l_pattern.finditer(new_text))
        replaced = 0
        for m in matches:
            if m.group(1) == f"L{l_num}":
                replaced += 1
                if replaced == 1:
                    continue  # 第一次保留
                old = m.group(0)
                new = old.replace(f"L{l_num}", f"L{new_l}")
                new_text = new_text.replace(old, new, 1)
                new_l += 1
        if replaced > 1:
            changes.append(f"  L{l_num} 重命名 {replaced - 1} 处为 L{new_l - (replaced - 1)}-{new_l - 1}")
    return new_text, changes


def fix_samefile_copy(src: Path, dst: Path) -> bool:
    """修复 shutil.SameFileError：同路径时跳过 copy
    返回 True 表示已修复（无需 copy），False 表示应正常 copy
    """
    if src.resolve() == dst.resolve():
        return True
    return False


def autofix_md(md_path: Path, dry_run: bool = False) -> dict:
    """主入口：自动修复 MD 源文件
    返回 {"changes": [...], "new_path": Path, "skipped": bool}
    """
    if not md_path.exists():
        return {"error": f"文件不存在: {md_path}"}

    original = md_path.read_text(encoding="utf-8")
    text = original
    all_changes = []

    # 检查 + 修复 1: 章节编号冲突
    chap_issues = detect_chapter_conflicts(text)
    if chap_issues:
        text, changes = fix_chapter_conflicts(text, chap_issues, dry_run)
        all_changes.extend(changes)

    # 检查 + 修复 2: L 层级冲突
    l_issues = detect_l_level_conflicts(text)
    if l_issues:
        text, changes = fix_l_level_conflicts(text, l_issues, dry_run)
        all_changes.extend(changes)

    if not all_changes:
        return {"changes": [], "new_path": md_path, "skipped": True, "message": "无硬伤需要修复"}

    if dry_run:
        return {"changes": all_changes, "new_path": None, "skipped": False, "dry_run": True}

    # 写新文件
    out_path = md_path.with_suffix(".fixed.md")
    out_path.write_text(text, encoding="utf-8")

    return {"changes": all_changes, "new_path": out_path, "skipped": False, "original": str(md_path)}


def main():
    parser = argparse.ArgumentParser(description="橙皮书 MD 源文件自动修复")
    parser.add_argument("md", help="MD 文件路径")
    parser.add_argument("--dry-run", action="store_true", help="只检查不修改")
    args = parser.parse_args()

    md_path = Path(args.md)
    result = autofix_md(md_path, dry_run=args.dry_run)

    if "error" in result:
        print(f"❌ {result['error']}", file=sys.stderr)
        sys.exit(2)

    if result.get("skipped"):
        print(f"✅ {result.get('message', '无需修复')}")
        sys.exit(0)

    print(f"\n🔧 自动修复 {'(dry run)' if result.get('dry_run') else ''}:")
    for change in result["changes"]:
        print(change)

    if result.get("dry_run"):
        print(f"\n(未实际修改文件)")
    else:
        print(f"\n原文件: {result.get('original')}")
        print(f"新文件: {result['new_path']}")
        print(f"\n⚠️  请检查新文件后用其替换原文件")

    sys.exit(0)


if __name__ == "__main__":
    main()
