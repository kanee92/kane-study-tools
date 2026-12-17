# 抽签。决定吃什么、抽谁回答问题，都行。
#   python3 random_picker.py 苹果 香蕉 橙子
#   python3 random_picker.py -n 2 苹果 香蕉 橙子   # 抽两个，不重复

import random
import sys


def pick(options, n=1):
    if not options:
        return []
    n = max(1, min(n, len(options)))
    return random.sample(options, n)


def main():
    args = sys.argv[1:]
    if not args or args[0] == "--demo":
        options = ["食堂", "外卖", "泡面", "不吃了"]
        print("选项：", "、".join(options))
        print("抽中：", pick(options)[0])
        if not args:
            print("用法：python3 random_picker.py 选项1 选项2 ...（-n 数量 可多抽）")
        return
    n = 1
    if args[0] == "--demo":
        pass
    if args and args[0] == "-n" and len(args) > 2:
        try:
            n = int(args[1])
        except ValueError:
            print("-n 后面要填数字。")
            return
        args = args[2:]
    result = pick(args, n)
    print("抽中：" + "、".join(result))


if __name__ == "__main__":
    main()
