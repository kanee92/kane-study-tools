# markdown 笔记搜索

笔记攒多了以后想找一句话在哪篇里，翻文件夹太慢。这个只读不改，递归扫 `.md`。

```bash
python3 markdown_notes.py search 关键词 ~/notes
python3 markdown_notes.py search 关键词 ~/notes --tag 复习
python3 markdown_notes.py tags ~/notes
python3 markdown_notes.py stats ~/notes
python3 markdown_notes.py index ~/notes -o index.md
```

标签认两种写法：正文里的 `#复习`，和文件头的 `tags: [复习, 高数]`。
`index` 按标签生成一份目录索引，没打标签的单独放最后。
