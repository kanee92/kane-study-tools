# 番茄钟。默认专注 25 分钟、休息 5 分钟，跑 4 轮。
#   python3 pomodoro_timer.py 45 10 3   # 改成 45/10，3 轮
#   python3 pomodoro_timer.py --demo    # 每段 3 秒，看个流程

import sys
import time


def countdown(label, seconds):
    # 倒计时，返回实际跑了多少秒（中途 Ctrl+C 也算）
    start = time.time()
    try:
        while True:
            left = seconds - (time.time() - start)
            if left <= 0:
                break
            mins, secs = divmod(int(left), 60)
            print(f"\r{label} 剩余 {mins:02d}:{secs:02d} ", end="", flush=True)
            time.sleep(0.2)
    except KeyboardInterrupt:
        print("\n已手动结束这一段。")
    print()
    return time.time() - start


def run(focus_min=25, break_min=5, rounds=4, long_break_min=15):
    print(f"番茄钟开始：专注 {focus_min} 分钟 / 休息 {break_min} 分钟，共 {rounds} 轮")
    print("按 Ctrl+C 可提前结束。\n")
    done_rounds = 0
    focus_seconds = 0.0
    for r in range(1, rounds + 1):
        print(f"--- 第 {r}/{rounds} 轮：专注 ---")
        focus_seconds += countdown("专注", focus_min * 60)
        done_rounds += 1
        print(f"第 {r} 轮专注完成！")
        if r < rounds:
            rest = long_break_min if r % 4 == 0 else break_min
            print(f"--- 休息 {rest} 分钟，站起来活动一下 ---")
            countdown("休息", rest * 60)
    print(f"\n统计：完成 {done_rounds} 轮，累计专注约 {focus_seconds / 60:.1f} 分钟。")


def main():
    args = sys.argv[1:]
    if args and args[0] == "--demo":
        # demo：每段 3 秒
        run(focus_min=3 / 60, break_min=3 / 60, rounds=2, long_break_min=3 / 60)
        return
    focus = float(args[0]) if len(args) > 0 else 25
    rest = float(args[1]) if len(args) > 1 else 5
    rounds = int(args[2]) if len(args) > 2 else 4
    run(focus, rest, rounds)


if __name__ == "__main__":
    main()
