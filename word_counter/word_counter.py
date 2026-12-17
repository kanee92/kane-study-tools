# 数一下一段文字有多少字。写报告凑篇幅的时候用。
#   python3 word_counter.py 文件.txt
#   echo "一段文字" | python3 word_counter.py

import re
import sys

DEMO_TEXT = """Learning a language takes patience and practice.
学习一门语言需要耐心和练习。

每天进步一点点，长期积累就会有很大的变化。
Small steps every day add up to big changes over time."""


def count(text):
    chars = len(text)
    chars_no_space = len(re.sub(r"\s", "", text))
    han = len(re.findall(r"[一-鿿]", text))
    english_words = len(re.findall(r"[A-Za-z]+(?:'[A-Za-z]+)?", text))
    lines = text.count("\n") + 1 if text else 0
    paragraphs = len([p for p in re.split(r"\n\s*\n", text) if p.strip()])
    sentences = len(re.findall(r"[。！？.!?]", text))
    return {
        "总字符（含空白）": chars,
        "字符（不含空白）": chars_no_space,
        "汉字": han,
        "英文单词": english_words,
        "行数": lines,
        "段落": paragraphs,
        "句子（按标点）": sentences,
    }


def report(text):
    for key, value in count(text).items():
        print(f"{key}：{value}")


def main():
    args = sys.argv[1:]
    if args and args[0] == "--demo":
        print(DEMO_TEXT)
        print("-" * 30)
        report(DEMO_TEXT)
    elif args:
        with open(args[0], encoding="utf-8") as f:
            report(f.read())
    elif not sys.stdin.isatty():
        report(sys.stdin.read())
    else:
        print("用法：python3 word_counter.py 文件.txt，或 --demo，或管道输入文本。")


if __name__ == "__main__":
    main()
