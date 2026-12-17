# CSV 快速看一眼：每列什么类型、缺多少、数值列的均值中位数。
# 还能按条件过滤、排序，最后导出一份 markdown 报告。
# 导出成绩表、记账表这种小文件，不想开 Excel 时用这个。

import argparse
import csv
import statistics
import sys
from pathlib import Path


def read_csv(path: Path):
    if not path.exists():
        sys.exit(f"文件不存在：{path}")
    # utf-8-sig 能吃掉 Excel 导出的 BOM，不然第一列列名会多出个怪字符
    with path.open(encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        if not reader.fieldnames:
            sys.exit("读不到表头，这文件可能不是 CSV。")
        rows = list(reader)
    return reader.fieldnames, rows


def to_number(value):
    try:
        return float(str(value).strip().replace(",", ""))
    except (ValueError, AttributeError):
        return None


def column_stats(rows, col):
    values = [(r.get(col) or "").strip() for r in rows]
    missing = sum(1 for v in values if v == "")
    present = [v for v in values if v != ""]
    numbers = [to_number(v) for v in present]
    numeric = bool(present) and all(n is not None for n in numbers)
    stats = {
        "col": col,
        "count": len(present),
        "missing": missing,
        "unique": len(set(present)),
        "numeric": numeric,
    }
    if numeric:
        stats.update(
            min=min(numbers), max=max(numbers),
            mean=statistics.fmean(numbers),
            median=statistics.median(numbers),
            stdev=statistics.pstdev(numbers) if len(numbers) > 1 else 0.0,
        )
    elif present:
        top = max(set(present), key=present.count)
        stats["top"] = (top, present.count(top))
    return stats


def fmt(x):
    return f"{x:.2f}".rstrip("0").rstrip(".") if isinstance(x, float) else str(x)


def summary_lines(fieldnames, rows):
    lines = [f"共 {len(rows)} 行，{len(fieldnames)} 列。", ""]
    for col in fieldnames:
        s = column_stats(rows, col)
        if s["numeric"]:
            lines.append(
                f"- {col}（数值）：{s['count']} 个，缺 {s['missing']}，"
                f"最小 {fmt(s['min'])}，最大 {fmt(s['max'])}，"
                f"均值 {fmt(s['mean'])}，中位数 {fmt(s['median'])}，标准差 {fmt(s['stdev'])}"
            )
        else:
            top = f"，最常见「{s['top'][0]}」出现 {s['top'][1]} 次" if "top" in s else ""
            lines.append(
                f"- {col}（文本）：{s['count']} 个，缺 {s['missing']}，"
                f"{s['unique']} 种取值{top}"
            )
    return lines


def parse_where(expr, fieldnames):
    # 支持 列=值、列>数字、列<数字、列>=数字、列<=数字、列!=值
    for op in (">=", "<=", "!=", "=", ">", "<"):
        if op in expr:
            col, _, raw = expr.partition(op)
            col, raw = col.strip(), raw.strip()
            if col not in fieldnames:
                sys.exit(f"没有这一列：{col}（现有列：{', '.join(fieldnames)}）")
            return col, op, raw
    sys.exit(f"过滤条件看不懂：{expr}，写法比如 score>=90 或 city=南京")


def apply_where(rows, col, op, raw):
    def keep(row):
        value = (row.get(col) or "").strip()
        a, b = to_number(value), to_number(raw)
        if a is not None and b is not None:
            left, right = a, b
        else:
            left, right = value, raw
        return {"=": left == right, "!=": left != right, ">": left > right,
                "<": left < right, ">=": left >= right, "<=": left <= right}[op]
    return [r for r in rows if keep(r)]


def sort_rows(rows, col, desc):
    def key(row):
        value = (row.get(col) or "").strip()
        num = to_number(value)
        # 数值列按数值排，文本按字符串排；空值永远放最后
        return (value == "", num if num is not None else value)
    try:
        return sorted(rows, key=key, reverse=desc)
    except TypeError:
        return sorted(rows, key=lambda r: (r.get(col) or ""), reverse=desc)


def table_lines(fieldnames, rows, limit):
    shown = rows[:limit] if limit else rows
    lines = [f"| {' | '.join(fieldnames)} |",
             "|" + "---|" * len(fieldnames)]
    for r in shown:
        cells = [str(r.get(c) or "").replace("|", "\\|") for c in fieldnames]
        lines.append("| " + " | ".join(cells) + " |")
    if len(rows) > len(shown):
        lines.append(f"\n（只显示前 {len(shown)} 行，一共 {len(rows)} 行）")
    return lines


def main() -> int:
    parser = argparse.ArgumentParser(description="CSV 统计 / 过滤 / 排序 / 导出报告")
    parser.add_argument("file", help="CSV 文件")
    parser.add_argument("--where", action="append", default=[],
                        help="过滤条件，可重复，如 --where score>=90")
    parser.add_argument("--sort", help="按哪列排序")
    parser.add_argument("--desc", action="store_true", help="降序")
    parser.add_argument("--limit", type=int, default=10, help="表格显示几行，0 是全部")
    parser.add_argument("--report", help="把报告写成 markdown 文件")
    args = parser.parse_args()

    path = Path(args.file)
    fieldnames, rows = read_csv(path)
    original = len(rows)
    for expr in args.where:
        col, op, raw = parse_where(expr, fieldnames)
        rows = apply_where(rows, col, op, raw)
    if args.sort:
        if args.sort not in fieldnames:
            sys.exit(f"没有这一列：{args.sort}（现有列：{', '.join(fieldnames)}）")
        rows = sort_rows(rows, args.sort, args.desc)

    out = [f"# {path.name} 分析", ""]
    if args.where:
        out.append(f"过滤条件：{'，'.join(args.where)}（{original} 行 → {len(rows)} 行）")
        out.append("")
    out += summary_lines(fieldnames, rows)
    out += ["", "## 数据", ""] + table_lines(fieldnames, rows, args.limit)
    text = "\n".join(out)

    if args.report:
        Path(args.report).write_text(text + "\n", encoding="utf-8")
        print(f"报告写好了：{args.report}")
    else:
        print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
