# 文件整理

下载文件夹堆满了的时候用。按类型（图片/文档/压缩包…）或者按修改月份分到子文件夹。

```bash
python3 file_organizer.py organize ~/Downloads            # 只预览，不动文件
python3 file_organizer.py organize ~/Downloads --apply    # 确认了再执行
python3 file_organizer.py organize ~/Downloads --by date --apply
python3 file_organizer.py undo ~/Downloads                # 全部搬回来
```

默认 dry-run 是故意的，整理文件这种事手滑一次很难收拾。
执行后会在目录里留一份 `.organize-log.json`，`undo` 靠它还原，顺带清掉空文件夹。
重名文件自动加 `_1`，不会覆盖。
