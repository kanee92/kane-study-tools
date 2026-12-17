# CSV 分析

导出的表不想开 Excel，就在终端里看：每列是数值还是文本、缺了多少、数值列的均值中位数标准差。

```bash
python3 csv_analyzer.py scores.csv
python3 csv_analyzer.py scores.csv --where score">=90" --sort score --desc
python3 csv_analyzer.py scores.csv --where city=南京 --report report.md
```

`--where` 可以重复用，支持 `= != > < >= <=`；数值列按数值比，文本列按字符串比。
`--report` 把结果写成 markdown，贴到笔记里正好。
