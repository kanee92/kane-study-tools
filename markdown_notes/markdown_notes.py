# 本地 markdown 笔记小工具：搜全文、看标签、生成索引。
# 笔记多了以后自带的搜索总是不顺手，就写了这个。只读，不改原文件。

import argparse
import re
import sys
from collections import Counter
from dataclasses import dataclass, field
from pathlib import Path

TAG_RE = re.compile(r"(?<![\w/])#([\w\u4e00-\u9fff][\w\u4e00-\u9fff/-]*)")
FRONT_TAGS_RE = re.compile(r"^tags:\s*\[(.*?)\]\s*$", re.M)


@dataclass
class Note:
    path: Path
    title: str
    tags: list = field(default_factory=list)
    words: int = 0
    lines: list = field(default_factory=list)


def count_words(text: str) -> int:
    # 中文按字数，英文按单词，混排时两个都算
    han = len(re.findall(r"[\u4e00-\u9fff]", text))
    en = len(re.findall(r"[A-Za-z][A-Za-z'-]*", text))
    return han + en


def load_note(path: Path) -> Note:
    text = path.read_text(encoding="utf-8", errors="replace")
    lines = text.splitlines()
    title = path.stem
    for line in lines:
        if line.startswith("# "):
            title = line[2:].strip() or title
            break
    tags = set(TAG_RE.findall(text))
    m = FRONT_TAGS_RE.search(text)
    if m:
        tags.update(t.strip().strip("'\"") for t in m.group(1).split(",") if t.strip())
    # 标题行里的 # 不是标签，TAG_RE 已经避开了 "# " 这种写法
    return Note(path=path, title=title, tags=sorted(tags),
                words=count_words(text), lines=lines)


def load_all(root: Path) -> list:
    if not root.exists():
        sys.exit(f"目录不存在：{root}")
    if root.is_file():
        return [load_note(root)]
    notes = []
    for p in sorted(root.rglob("*.md")):
        if any(part.startswith(".") for part in p.relative_to(root).parts):
            continue  # 跳过 .git 之类的隐藏目录
        try:
            notes.append(load_note(p))
        except OSError as e:
            print(f"跳过 {p}：{e}", file=sys.stderr)
    return notes


def cmd_search(args) -> int:
    notes = load_all(Path(args.dir))
    if args.tag:
        notes = [n for n in notes if args.tag in n.tags]
    hits = 0
    for note in notes:
        for i, line in enumerate(note.lines, 1):
            if args.query.lower() in line.lower():
                print(f"{note.path}:{i}: {line.strip()}")
                hits += 1
                if args.limit and hits >= args.limit:
                    return 0
    if not hits:
        print("没找到。")
    return 0


def cmd_tags(args) -> int:
    notes = load_all(Path(args.dir))
    counter = Counter(tag for n in notes for tag in n.tags)
    if not counter:
        print("一篇带标签的都没有。")
        return 0
    for tag, n in counter.most_common():
        print(f"#{tag}\t{n} 篇")
    return 0


def cmd_stats(args) -> int:
    notes = load_all(Path(args.dir))
    if not notes:
        print("这个目录下没有 .md 文件。")
        return 0
    total = sum(n.words for n in notes)
    print(f"共 {len(notes)} 篇，合计约 {total} 字，平均每篇 {total // len(notes)} 字。")
    print("\n最长的几篇：")
    for n in sorted(notes, key=lambda x: x.words, reverse=True)[:5]:
        print(f"  {n.words:>6} 字  {n.title}（{n.path.name}）")
    return 0


def cmd_index(args) -> int:
    root = Path(args.dir)
    notes = load_all(root)
    out = ["# 笔记索引", ""]
    by_tag = {}
    untagged = []
    for n in notes:
        if n.tags:
            for t in n.tags:
                by_tag.setdefault(t, []).append(n)
        else:
            untagged.append(n)
    for tag in sorted(by_tag):
        out.append(f"## #{tag}")
        out.append("")
        for n in by_tag[tag]:
            rel = n.path.relative_to(root) if root.is_dir() else n.path.name
            out.append(f"- [{n.title}]({rel}) · 约 {n.words} 字")
        out.append("")
    if untagged:
        out.append("## 没打标签")
        out.append("")
        for n in untagged:
            rel = n.path.relative_to(root) if root.is_dir() else n.path.name
            out.append(f"- [{n.title}]({rel}) · 约 {n.words} 字")
        out.append("")
    text = "\n".join(out)
    if args.output:
        Path(args.output).write_text(text, encoding="utf-8")
        print(f"写好了：{args.output}（{len(notes)} 篇）")
    else:
        print(text)
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="本地 Markdown 笔记：搜索 / 标签 / 统计 / 索引")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("search", help="全文搜索")
    p.add_argument("query")
    p.add_argument("dir", nargs="?", default=".", help="笔记目录，默认当前目录")
    p.add_argument("--tag", help="只搜带这个标签的")
    p.add_argument("--limit", type=int, default=0, help="最多显示几条，0 是不限")
    p.set_defaults(func=cmd_search)

    for name, func, help_text in [
        ("tags", cmd_tags, "列出所有标签"),
        ("stats", cmd_stats, "篇数和字数统计"),
    ]:
        p = sub.add_parser(name, help=help_text)
        p.add_argument("dir", nargs="?", default=".")
        p.set_defaults(func=func)

    p = sub.add_parser("index", help="按标签生成索引")
    p.add_argument("dir", nargs="?", default=".")
    p.add_argument("-o", "--output", help="写到文件，不写就打印")
    p.set_defaults(func=cmd_index)

    args = parser.parse_args()
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
