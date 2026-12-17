# 习惯打卡。数据存 habits.json，不进仓库。
#   python3 habit_tracker.py --demo   # 例子，不写文件

import json
import os
import sys
from datetime import date, timedelta

DATA_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "habits.json")


def load():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, encoding="utf-8") as f:
            return json.load(f)
    return {}


def save(habits):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(habits, f, ensure_ascii=False, indent=2)


def streak(days, today=None):
    # 连续打了几天。今天还没打的话从昨天往前数
    today = today or date.today()
    day_set = set(days)
    cursor = today if today.isoformat() in day_set else today - timedelta(days=1)
    count = 0
    while cursor.isoformat() in day_set:
        count += 1
        cursor -= timedelta(days=1)
    return count


def month_rate(days, today=None):
    # 这个月打了几天 / 已经过了几天
    today = today or date.today()
    prefix = today.strftime("%Y-%m")
    done = sum(1 for d in days if d.startswith(prefix))
    return done, today.day


def show(habits):
    if not habits:
        print("还没有习惯，先添加一个吧。")
        return
    today = date.today().isoformat()
    for name, days in habits.items():
        done, elapsed = month_rate(days)
        mark = "今天已打卡" if today in days else "今天未打卡"
        print(f"{name}：连续 {streak(days)} 天，本月 {done}/{elapsed} 天，{mark}")


def main():
    if len(sys.argv) > 1 and sys.argv[1] == "--demo":
        today = date.today()
        demo = {
            "早起": [(today - timedelta(days=i)).isoformat() for i in range(5)],
            "背单词": [(today - timedelta(days=i)).isoformat() for i in (0, 2, 3)],
        }
        show(demo)
        return
    habits = load()
    while True:
        print("\n1 添加习惯  2 今日打卡  3 查看统计  0 退出")
        choice = input("选：").strip()
        if choice == "1":
            name = input("习惯名：").strip()
            if name and name not in habits:
                habits[name] = []
                save(habits)
                print(f"已添加习惯：{name}")
            else:
                print("习惯名不能为空或已存在。")
        elif choice == "2":
            if not habits:
                print("还没有习惯，先添加一个吧。")
                continue
            names = list(habits)
            for i, name in enumerate(names, 1):
                print(f"  {i}. {name}")
            try:
                idx = int(input("打卡哪个（序号）：").strip()) - 1
                name = names[idx]
            except (ValueError, IndexError):
                print("序号不对。")
                continue
            today = date.today().isoformat()
            if today in habits[name]:
                print("今天已经打过卡了。")
            else:
                habits[name].append(today)
                save(habits)
                print(f"{name} 打卡成功，连续 {streak(habits[name])} 天！")
        elif choice == "3":
            show(habits)
        elif choice == "0":
            break
        else:
            print("输入 0-3。")


if __name__ == "__main__":
    main()
