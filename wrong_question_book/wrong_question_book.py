# 错题本，命令行版。
# 题目存同目录 questions.json，这个文件不进仓库，自己留着。

import json
import os
import random

DATA_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "questions.json")


def load():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, encoding="utf-8") as f:
            return json.load(f)
    return []


def save(questions):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(questions, f, ensure_ascii=False, indent=2)


def add_question(questions):
    subject = input("科目：").strip()
    title = input("题目：").strip()
    answer = input("答案/解法：").strip()
    if not title:
        print("题目不能为空。")
        return
    questions.append({"subject": subject, "title": title,
                      "answer": answer, "known": False})
    save(questions)
    print(f"已添加，共 {len(questions)} 道。")


def quiz(questions):
    if not questions:
        print("错题本是空的，先添加几道吧。")
        return
    subject = input("抽哪个科目（直接回车=全部）：").strip()
    pool = [q for q in questions if not subject or q["subject"] == subject]
    if not pool:
        print("这个科目没有题。")
        return
    q = random.choice(pool)
    print(f"\n[{q['subject']}] {q['title']}")
    input("想好了按回车看答案…")
    print(f"答案：{q['answer']}")
    mark = input("会了输入 y，还不会直接回车：").strip().lower()
    q["known"] = mark == "y"
    save(questions)
    print("已标记。")


def show_stats(questions):
    if not questions:
        print("错题本是空的。")
        return
    known = sum(1 for q in questions if q["known"])
    print(f"共 {len(questions)} 道，已掌握 {known} 道，还不会 {len(questions) - known} 道。")
    subjects = {}
    for q in questions:
        subjects[q["subject"]] = subjects.get(q["subject"], 0) + 1
    for name, count in sorted(subjects.items()):
        print(f"  {name}: {count} 道")


def main():
    questions = load()
    while True:
        print("\n1 添加错题  2 随机抽题  3 查看统计  0 退出")
        choice = input("选：").strip()
        if choice == "1":
            add_question(questions)
        elif choice == "2":
            quiz(questions)
        elif choice == "3":
            show_stats(questions)
        elif choice == "0":
            break
        else:
            print("输入 0-3。")


if __name__ == "__main__":
    main()
