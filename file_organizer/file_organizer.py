# 文件整理：把一个目录里的文件按类型或月份分到子文件夹。
# 默认只预览（dry-run），确认没问题加 --apply 才真动。
# 动过的文件会写一份日志，--undo 可以原样搬回来。

import argparse
import json
import shutil
import sys
from datetime import datetime
from pathlib import Path

# 扩展名 -> 文件夹名，没列到的进「其他」
CATEGORIES = {
    "图片": {".jpg", ".jpeg", ".png", ".gif", ".webp", ".bmp", ".svg", ".heic"},
    "文档": {".pdf", ".doc", ".docx", ".xls", ".xlsx", ".ppt", ".pptx", "txt", ".md"},
    "压缩包": {".zip", ".rar", ".7z", ".tar", ".gz"},
    "音频": {".mp3", ".wav", ".flac", ".m4a", ".ogg"},
    "视频": {".mp4", ".mov", ".mkv", ".avi", ".webm"},
    "代码": {".py", ".js", ".ts", ".html", ".css", ".c", ".cpp", ".java", ".json"},
    "安装包": {".exe", ".msi", ".dmg", ".apk", ".deb"},
}
EXT_TO_DIR = {ext: name for name, exts in CATEGORIES.items() for ext in exts}
LOG_NAME = ".organize-log.json"


def target_dir(path: Path, by: str) -> str:
    if by == "date":
        return datetime.fromtimestamp(path.stat().st_mtime).strftime("%Y-%m")
    return EXT_TO_DIR.get(path.suffix.lower(), "其他")


def plan(root: Path, by: str):
    moves = []
    for p in sorted(root.iterdir()):
        if not p.is_file() or p.name.startswith("."):
            continue
        dest_dir = root / target_dir(p, by)
        dest = dest_dir / p.name
        # 重名就加 _1 _2，不覆盖已有文件
        n = 1
        while dest.exists() or any(d == dest for _, d in moves):
            dest = dest_dir / f"{p.stem}_{n}{p.suffix}"
            n += 1
        moves.append((p, dest))
    return moves


def cmd_organize(args) -> int:
    root = Path(args.dir)
    if not root.is_dir():
        sys.exit(f"目录不存在：{root}")
    moves = plan(root, args.by)
    if not moves:
        print("没什么可整理的。")
        return 0
    for src, dest in moves:
        print(f"{src.name}  ->  {dest.parent.name}/{dest.name}")
    if not args.apply:
        print(f"\n共 {len(moves)} 个文件。上面只是预览，没动任何文件；确认后加 --apply。")
        return 0
    log = []
    for src, dest in moves:
        dest.parent.mkdir(exist_ok=True)
        shutil.move(str(src), str(dest))
        log.append({"from": str(src), "to": str(dest)})
    log_path = root / LOG_NAME
    log_path.write_text(json.dumps(log, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"\n整理完了，{len(log)} 个文件。撤销日志：{log_path}")
    print(f"想反悔：python3 file_organizer.py undo {root}")
    return 0


def cmd_undo(args) -> int:
    root = Path(args.dir)
    log_path = root / LOG_NAME
    if not log_path.exists():
        sys.exit(f"找不到撤销日志：{log_path}")
    log = json.loads(log_path.read_text(encoding="utf-8"))
    restored, skipped = 0, 0
    for entry in reversed(log):
        src, dest = Path(entry["to"]), Path(entry["from"])
        if not src.exists() or dest.exists():
            print(f"跳过 {src.name}（源文件不在，或原位置已有同名文件）")
            skipped += 1
        else:
            shutil.move(str(src), str(dest))
            restored += 1
    # 清掉整理时建的空文件夹
    for entry in root.rglob("*"):
        folder = entry.parent
        try:
            folder.rmdir()
        except OSError:
            pass
    if not skipped:
        log_path.unlink()
    print(f"整理完了，{len(log)} 个文件。撤销日志：{log_path}")
    print(f"搬回来了 {restored} 个" + (f"，跳过 {skipped} 个，日志保留。" if skipped else "，日志已删。"))
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="按类型/月份整理文件，默认预览，可撤销")
    sub = parser.add_subparsers(dest="cmd")

    p = sub.add_parser("organize", help="整理（默认只预览）")
    p.add_argument("dir", nargs="?", default=".")
    p.add_argument("--by", choices=["ext", "date"], default="ext",
                   help="ext 按类型分，date 按修改月份分")
    p.add_argument("--apply", action="store_true", help="真执行，不加就只预览")
    p.set_defaults(func=cmd_organize)

    p = sub.add_parser("undo", help="按日志把文件搬回来")
    p.add_argument("dir", nargs="?", default=".")
    p.set_defaults(func=cmd_undo)

    args = parser.parse_args()
    if not getattr(args, "func", None):
        parser.print_help()
        return 1
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
