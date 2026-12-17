# 单词卡片。第一次跑会塞 20 个词进去，之后存 cards.json。
# 抽背的时候优先抽还没掌握的。

import json
import os
import random

DATA_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "cards.json")

# 先塞的 20 个词，(英文, 释义)
SEED_WORDS = [
    ("achieve", "实现，达到"), ("benefit", "好处，受益"),
    ("challenge", "挑战"), ("develop", "发展，开发"),
    ("environment", "环境"), ("familiar", "熟悉的"),
    ("generous", "慷慨的"), ("habit", "习惯"),
    ("improve", "提高，改善"), ("journey", "旅程"),
    ("knowledge", "知识"), ("language", "语言"),
    ("manage", "管理，应付"), ("necessary", "必要的"),
    ("opportunity", "机会"), ("patient", "耐心的；病人"),
    ("quality", "质量，品质"), ("resource", "资源"),
    ("schedule", "日程，安排"), ("tradition", "传统"),
]


def load():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, encoding="utf-8") as f:
            return json.load(f)
    cards = [{"word": w, "meaning": m, "known": False} for w, m in SEED_WORDS]
    save(cards)
    return cards


def save(cards):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(cards, f, ensure_ascii=False, indent=2)


def add_card(cards):
    word = input("英文单词：").strip()
    meaning = input("中文释义：").strip()
    if not word or not meaning:
        print("单词和释义都不能为空。")
        return
    cards.append({"word": word, "meaning": meaning, "known": False})
    save(cards)
    print(f"已添加，共 {len(cards)} 张卡片。")


def quiz(cards):
    if not cards:
        print("卡片是空的，先添加几个吧。")
        return
    unknown = [c for c in cards if not c["known"]]
    pool = unknown or cards
    card = random.choice(pool)
    print(f"\n{card['word']}")
    input("想好了按回车看释义…")
    print(f"释义：{card['meaning']}")
    mark = input("掌握了输入 y，还不熟直接回车：").strip().lower()
    card["known"] = mark == "y"
    save(cards)
    print("已标记。")


def show_stats(cards):
    if not cards:
        print("卡片是空的。")
        return
    known = sum(1 for c in cards if c["known"])
    print(f"共 {len(cards)} 张，已掌握 {known} 张，还不熟 {len(cards) - known} 张。")


def main():
    cards = load()
    while True:
        print("\n1 添加单词  2 随机抽背  3 查看统计  0 退出")
        choice = input("选：").strip()
        if choice == "1":
            add_card(cards)
        elif choice == "2":
            quiz(cards)
        elif choice == "3":
            show_stats(cards)
        elif choice == "0":
            break
        else:
            print("输入 0-3。")


if __name__ == "__main__":
    main()
