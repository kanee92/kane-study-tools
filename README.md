# kane-study-tools

平时写的小东西，凑一起放这了。都是单文件 Python，不用装包，clone 下来就能跑。

有的是上课汇报顺手拆出来的，有的是复习的时候嫌现成的 App 太重，自己糊了一个。写得不算好，够用。

Small Python scripts I wrote for studying. Single file each, standard library only.

## 有什么

| 目录 | 干什么的 |
|---|---|
| `heart_popup/` | 160 个 tkinter 小窗口拼一颗心 |
| `wrong_question_book/` | 错题本，随机抽题自测 |
| `study_planner/` | 考试倒计时 + 今天的任务 |
| `english_practice/` | 中译英练习，内置 20 句 |
| `pomodoro_timer/` | 番茄钟 |
| `flashcard/` | 背单词，抽背 |
| `gpa_calculator/` | 算绩点 |
| `habit_tracker/` | 习惯打卡 |
| `word_counter/` | 数文章有多少字 |
| `random_picker/` | 抽签 |
| `markdown_notes/` | 本地笔记全文搜索、标签、生成索引 |
| `csv_analyzer/` | CSV 列统计、过滤排序、导出 markdown 报告 |
| `file_organizer/` | 按类型/月份整理文件，先预览，可撤销 |

## 跑一下

Python 3.8 以上就行，每个都是独立的：

```bash
python3 heart_popup/heart_popup.py
python3 wrong_question_book/wrong_question_book.py
python3 pomodoro_timer/pomodoro_timer.py --demo
```

具体用法看各目录的 README，没几行。

## 说明

- 错题、单词、打卡数据都存各自目录的 json 里，已经 gitignore 了，不会传上来。
- 爱心弹窗要图形界面，服务器上跑不了。
- 绩点换算按 5.0 制写的，学校规则不一样自己改 `score_to_point`。

MIT，随便用。
