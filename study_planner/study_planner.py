# 考试倒计时 + 今天要干啥。
# EXAMS 和 DAILY_TASKS 里是例子，换成自己的。

from datetime import date

# (考试名, 日期)，例子而已
EXAMS = [
    ("高数", date(2027, 1, 10)),
    ("英语", date(2027, 1, 15)),
    ("物理", date(2027, 1, 20)),
]

# (任务, 大概几分钟)
DAILY_TASKS = [
    ("英语练习", 40),
    ("错题复习", 30),
    ("主科刷题", 60),
    ("整理笔记", 20),
]


def countdown(today=None):
    today = today or date.today()
    print(f"今天 {today.isoformat()}")
    upcoming = sorted((d, name) for name, d in EXAMS if d >= today)
    if not upcoming:
        print("EXAMS 里的日期都过了，换成自己的吧。")
        return
    for d, name in upcoming:
        days = (d - today).days
        label = "就是今天" if days == 0 else f"还有 {days} 天"
        print(f"  {name}（{d.isoformat()}）：{label}")


def daily_plan():
    total = sum(m for _, m in DAILY_TASKS)
    print(f"\n今日任务（合计约 {total} 分钟）：")
    for i, (task, minutes) in enumerate(DAILY_TASKS, 1):
        print(f"  {i}. {task} — {minutes} 分钟")
    print("做不完就算了，先挑最要紧的做。")


def main():
    countdown()
    daily_plan()


if __name__ == "__main__":
    main()
