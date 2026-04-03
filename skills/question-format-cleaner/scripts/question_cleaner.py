#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import argparse
import os
import re
from typing import Dict, List, Tuple

QUESTION_TYPES = [
    "多选题", "单选题", "判断题", "填空题", "简答题", "问答题", "计算题", "题目"
]

RE_HEADER = re.compile(r'^\s*\[(?:' + '|'.join(map(re.escape, QUESTION_TYPES)) + r')\]')
RE_DIFFICULTY = re.compile(r'\[难度:\s*\d+\]')
RE_SCORE = re.compile(r'\[分数[：:]\s*(?:\d+(?:\.\d+)?)\s*\]')
RE_ANSWER = re.compile(r'^\s*\[答案\]', re.M)
RE_SOLUTION = re.compile(r'^\s*\[解析\]', re.M)
RE_SECTION = re.compile(r'^\s*\[章节\]', re.M)
RE_KPOINT = re.compile(r'^\s*\[知识点\]', re.M)
RE_CHAPTER_LINE = re.compile(r'^\s*第\s*(\d+)\s*章\s*[：:]?\s*(.*\S)?\s*$')
RE_CHAPTER_TAG_MAIN = re.compile(r'^\s*\[章节\]\s*第\s*(\d+)\s*章\s*(.*\S)?\s*$')
RE_CHAPTER_TAG_NUM = re.compile(r'^\s*\[章节\]\s*(\d+)(?:\.\d+)*\s*(.*\S)?\s*$')
RE_MD_ESCAPE = re.compile(r'\\([\\`*_{}\[\]()#+\-.!])')


def parse_chapter_map(text: str) -> Dict[str, str]:
    chapter_map: Dict[str, str] = {}
    for raw in text.strip().splitlines():
        line = raw.strip()
        if not line:
            continue
        # 支持：第1章 标题 / 1. 标题 / 第1章：标题
        match = re.match(r'第?(\d+)\s*[章\.:：、]?\s*(.+)', line)
        if match:
            num = match.group(1)
            title = match.group(2).strip()
            chapter_map[num] = title
    return chapter_map


def extract_chapter_map_from_content(content: str) -> Dict[str, str]:
    """从原文件自动提取并去重章节目录（第X章）。"""
    chapter_map: Dict[str, str] = {}

    def upsert(num: str, title: str) -> None:
        if not title:
            title = "未知章节"
        if num not in chapter_map:
            chapter_map[num] = title
            return
        if chapter_map[num] == "未知章节" and title != "未知章节":
            chapter_map[num] = title

    for raw in content.splitlines():
        line = raw.strip()

        # 1) [章节]第X章 标题
        m = RE_CHAPTER_TAG_MAIN.match(line)
        if m:
            upsert(m.group(1), (m.group(2) or "").strip())
            continue

        # 2) 第X章 标题
        m = RE_CHAPTER_LINE.match(line)
        if m:
            upsert(m.group(1), (m.group(2) or "").strip())
            continue

        # 3) [章节]X.Y 标题（仅在没有主章节标题时兜底章号）
        m = RE_CHAPTER_TAG_NUM.match(line)
        if m:
            upsert(m.group(1), "未知章节")

    return chapter_map


def sorted_chapter_items(chapter_map: Dict[str, str]) -> List[Tuple[str, str]]:
    return sorted(chapter_map.items(), key=lambda x: int(x[0]))


def format_chapter_title(match: re.Match, chapter_map: Dict[str, str]) -> str:
    chapter_num = match.group(1)
    rest_of_line = match.group(2)
    title = chapter_map.get(chapter_num, "未知章节")
    return f"[章节]第{chapter_num}章 {title}\n[知识点]{chapter_num}{rest_of_line}"


def unescape_markdown(text: str) -> str:
    """默认去掉 Markdown 转义，按原文字符输出。"""
    return RE_MD_ESCAPE.sub(r'\1', text)


def check_block(
    block_lines: List[str],
    require_solution: bool,
    require_kpoint: bool,
) -> List[str]:
    text = '\n'.join(block_lines)
    missing: List[str] = []

    header = block_lines[0] if block_lines else ""
    if not RE_DIFFICULTY.search(header):
        missing.append('难度')
    if not RE_SCORE.search(header):
        missing.append('分数')

    if not RE_ANSWER.search(text):
        missing.append('答案')
    if not RE_SECTION.search(text):
        missing.append('章节')
    if require_solution and not RE_SOLUTION.search(text):
        missing.append('解析')
    if require_kpoint and not RE_KPOINT.search(text):
        missing.append('知识点')

    return missing


def save_chunk(question_blocks: List[List[str]], count: int, output_dir: str, output_prefix: str, encoding: str) -> None:
    filename = f"{output_prefix}{count}.txt"
    filepath = os.path.join(output_dir, filename)

    out_lines: List[str] = []
    for block in question_blocks:
        out_lines.extend(block)
        out_lines.append("")

    with open(filepath, 'w', encoding=encoding) as f:
        f.write('\n'.join(out_lines).rstrip() + '\n')

    print(f"   -> 已保存: {filename} ({len(out_lines)} 行)")


def write_catalog(output_dir: str, catalog_name: str, chapter_map: Dict[str, str], encoding: str) -> None:
    path = os.path.join(output_dir, catalog_name)
    items = sorted_chapter_items(chapter_map)
    lines = [f"第{num}章 {title}" for num, title in items]
    with open(path, 'w', encoding=encoding) as f:
        f.write('\n'.join(lines) + ('\n' if lines else ''))
    print(f"📚 章节目录已保存: {path}")


def write_unknown_chapter_report(output_dir: str, unknown_nums: List[str], encoding: str) -> str:
    path = os.path.join(output_dir, "未知章节提示.txt")
    lines = [
        "检测到以下章节未能识别到标题（显示为“未知章节”）：",
        *[f"- 第{num}章" for num in unknown_nums],
        "",
        "建议提供完整目录文件（--chapter-file）或章节文本（--chapter-text）后重跑，以得到准确章节名。",
    ]
    with open(path, "w", encoding=encoding) as f:
        f.write("\n".join(lines) + "\n")
    return path


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="题库文件格式清洗与分卷")
    parser.add_argument('--input', '-i', required=True, help='输入题库文件（Markdown）')
    parser.add_argument('--output-dir', '-o', default='处理结果_终极版', help='输出目录')
    parser.add_argument('--output-prefix', default='exam_final_', help='输出文件前缀')
    parser.add_argument('--split-limit', type=int, default=2000, help='每个输出文件的最大行数（按题目边界切分）')
    parser.add_argument('--encoding', default='utf-8', help='文件编码')

    parser.add_argument('--chapter-text', default='', help='可选：手工章节文本，多行字符串')
    parser.add_argument('--chapter-file', default='', help='可选：章节文本文件路径')
    parser.add_argument('--catalog-name', default='章节目录.txt', help='提取目录文件名')
    parser.add_argument('--report-name', default='错误报告.txt', help='错误报告文件名')

    parser.add_argument('--require-solution', action='store_true', help='是否要求每题必须包含[解析]')
    parser.add_argument('--require-kpoint', action='store_true', help='是否要求每题必须包含[知识点]')
    return parser.parse_args()


def main() -> None:
    args = parse_args()

    print("🚀 启动 Skill: 智能试题清洗、校验与分卷...")

    if not os.path.exists(args.input):
        print(f"❌ 错误: 找不到文件 '{args.input}'")
        return

    if not os.path.exists(args.output_dir):
        os.makedirs(args.output_dir)

    print("1️⃣  正在读取文件...")
    with open(args.input, 'r', encoding=args.encoding, errors='ignore') as f:
        content = f.read()

    # 章节映射优先级：chapter-file > chapter-text > 自动提取
    chapter_map: Dict[str, str] = {}
    if args.chapter_file and os.path.exists(args.chapter_file):
        with open(args.chapter_file, 'r', encoding=args.encoding, errors='ignore') as f:
            chapter_map = parse_chapter_map(f.read())
    elif args.chapter_text.strip():
        chapter_map = parse_chapter_map(args.chapter_text)
    else:
        chapter_map = extract_chapter_map_from_content(content)

    print(f"\n📖 已解析章节映射（共 {len(chapter_map)} 章）:")
    for num, title in sorted_chapter_items(chapter_map):
        print(f"   第{num}章: {title}")

    write_catalog(args.output_dir, args.catalog_name, chapter_map, args.encoding)

    unknown_nums = [num for num, title in sorted_chapter_items(chapter_map) if title == "未知章节"]
    if unknown_nums:
        warn_line = "、".join([f"第{num}章" for num in unknown_nums])
        print(f"\n⚠️  发现未知章节：{warn_line}")
        report_path = write_unknown_chapter_report(args.output_dir, unknown_nums, args.encoding)
        print(f"📄 未知章节提示已保存: {report_path}")

    print("\n2️⃣  正在执行文本清洗...")
    content = content.replace("难度：", "难度:").replace("分数：", "分数:")
    content = content.replace("[A]正确", "").replace("[B]错误", "")

    # [章节]2.xxx -> [章节]第2章 标题 + [知识点]2.xxx
    content = re.sub(
        r"\[章节\]\s*(\d+)(\..+)",
        lambda m: format_chapter_title(m, chapter_map),
        content,
    )

    # [A] A. xxxx -> [A]xxxx
    content = re.sub(r"(\[[A-Z]\])\s*[A-Z]\.\s*(.*)", r"\1\2", content)
    # 默认不保留 Markdown 转义反斜杠（如 \[ \] \*）
    content = unescape_markdown(content)

    print("3️⃣  正在按题目分块并校验（不合格题目将删除）...")

    lines: List[str] = []
    for raw in content.splitlines():
        if not raw.strip():
            continue
        # 保留左侧缩进，避免代码行被压平
        lines.append(raw.rstrip())

    valid_questions: List[List[str]] = []
    error_report: List[str] = []

    current_block: List[str] = []
    current_start = None

    def flush_current() -> None:
        nonlocal current_block, current_start
        if not current_block:
            return

        missing = check_block(current_block, args.require_solution, args.require_kpoint)
        if missing:
            error_report.append(
                f"题目起始行 {current_start} 缺失字段：{'，'.join(missing)} -> 已删除"
            )
        else:
            valid_questions.append(current_block)

        current_block = []
        current_start = None

    for i, line in enumerate(lines, start=1):
        if RE_HEADER.match(line):
            flush_current()
            current_block = [line.lstrip()]
            current_start = i
        elif current_block:
            current_block.append(line)

    flush_current()

    report_path = os.path.join(args.output_dir, args.report_name)

    if not valid_questions:
        print("❌ 没有可输出的合格题目。")
        with open(report_path, 'w', encoding=args.encoding) as f:
            f.write('\n'.join(error_report) if error_report else "未识别到题目头。")
        print(f"📄 错误报告已保存至: {report_path}")
        return

    print("4️⃣  正在分卷输出...")
    file_count = 1
    chunk_blocks: List[List[str]] = []
    chunk_line_count = 0

    for block in valid_questions:
        need_lines = len(block) + 1
        if chunk_blocks and (chunk_line_count + need_lines > args.split_limit):
            save_chunk(chunk_blocks, file_count, args.output_dir, args.output_prefix, args.encoding)
            file_count += 1
            chunk_blocks = []
            chunk_line_count = 0

        chunk_blocks.append(block)
        chunk_line_count += need_lines

    if chunk_blocks:
        save_chunk(chunk_blocks, file_count, args.output_dir, args.output_prefix, args.encoding)

    print("\n" + "=" * 46)
    print(f"🎉 处理完成！共生成 {file_count} 个文件。")
    print(f"✅ 合格题目：{len(valid_questions)}")
    print(f"🗑️ 删除题目：{len(error_report)}")
    print(f"📂 输出目录: {args.output_dir}")
    print("=" * 46)

    if error_report:
        with open(report_path, 'w', encoding=args.encoding) as f:
            f.write('\n'.join(error_report))
        print(f"\n📄 错误报告已保存至: {report_path}")
    else:
        print("✅ 所有题目字段齐全。")


if __name__ == '__main__':
    main()
