# 算绩点。百分制转绩点用的 5.0 制分段，90 分以上 5.0。
# 学校规则不一样的话改 score_to_point 就行。
#   python3 gpa_calculator.py --demo   # 先看个例子

import sys

# --demo 用的例子：(课程, 学分, 成绩)
EXAMPLE_COURSES = [
    ("高数", 5, 92),
    ("英语", 3, 88),
    ("编程", 3, 95),
    ("体育", 2, 85),
    ("实验课", 1, 90),
]


def score_to_point(score):
    # 百分制 -> 绩点，5.0 制
    if score >= 90:
        return 5.0
    if score >= 85:
        return 4.5
    if score >= 80:
        return 4.0
    if score >= 75:
        return 3.5
    if score >= 70:
        return 3.0
    if score >= 65:
        return 2.5
    if score >= 60:
        return 2.0
    return 0.0


def calculate(courses):
    # 返回 (总学分, 平均分, 绩点)，都按学分加权
    total_credits = sum(c for _, c, _ in courses)
    if total_credits == 0:
        return 0, 0.0, 0.0
    avg = sum(c * s for _, c, s in courses) / total_credits
    gpa = sum(c * score_to_point(s) for _, c, s in courses) / total_credits
    return total_credits, avg, gpa


def report(courses):
    print(f"\n{'课程':<14}{'学分':>6}{'成绩':>8}{'绩点':>8}")
    for name, credits, score in courses:
        print(f"{name:<14}{credits:>6}{score:>8}{score_to_point(score):>8.1f}")
    total, avg, gpa = calculate(courses)
    print(f"\n总学分 {total}，加权平均分 {avg:.2f}，加权绩点 {gpa:.3f}")


def main():
    if len(sys.argv) > 1 and sys.argv[1] == "--demo":
        report(EXAMPLE_COURSES)
        return
    courses = []
    print("逐门输入课程，课程名直接回车结束。")
    while True:
        name = input("课程名：").strip()
        if not name:
            break
        try:
            credits = float(input("学分：").strip())
            score = float(input("成绩（百分制）：").strip())
        except ValueError:
            print("学分和成绩要填数字，这门跳过。")
            continue
        courses.append((name, credits, score))
    if courses:
        report(courses)
    else:
        print("没有输入课程。")


if __name__ == "__main__":
    main()
