# Kane Study Tools

一组为学生日常学习写的小工具，纯 Python 标准库，零依赖，开箱即用。
A small collection of study tools written in pure Python (standard library only, zero dependencies).

## 工具一览 / Tools

| 目录 | 工具 | 说明 |
|---|---|---|
| `heart_popup/` | 爱心弹窗 Heart Popup | tkinter 弹窗按爱心曲线排布，160 个窗口拼成一颗心 |
| `wrong_question_book/` | 错题本 Wrong Question Book | 命令行添加错题、随机抽题自测、标记会/不会，JSON 存储 |
| `study_planner/` | 学习计划 Study Planner | 考试倒计时 + 每日任务生成（通用示例数据，可改） |
| `english_practice/` | 英语翻译练习 English Practice | 随机出中文句，自己先译，再对照参考译文，内置 20 句 |

## 运行方法 / Usage

需要 Python 3.8+。每个工具独立运行：

```bash
python3 heart_popup/heart_popup.py
python3 wrong_question_book/wrong_question_book.py
python3 study_planner/study_planner.py
python3 english_practice/english_practice.py
```

各子目录有自己的 README，写了具体用法。

## 为什么做这个 / Why

学习工具不该复杂：记下错题、随机抽出来自测、把大目标拆成每天的任务、每天练几句翻译。
这些小工具就是把这几件事做成能直接跑的代码，也方便在此基础上继续改。

Study tools should stay simple: record mistakes, quiz yourself at random,
break big goals into daily tasks, and translate a few sentences every day.

## License

MIT © Kane
