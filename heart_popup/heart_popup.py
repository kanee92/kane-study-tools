# 爱心弹窗。160 个小窗口按爱心曲线排，拼出来一颗心。
# 关任意一个，或者按 Esc，全关。

import math
import random
import tkinter as tk

WINDOW_COUNT = 160          # 窗口个数，改小一点心会稀疏些
MESSAGES = [                # 窗口里写的话，随便换
    "加油", "你很棒", "保持好奇", "慢慢来",
    "今天也要开心", "相信自己", "一步一步来", "未来可期",
]
COLORS = ["#ffd6e0", "#ffc2d4", "#ffb3c6", "#ff8fab", "#ffe5ec"]


def heart_point(t):
    # 爱心曲线，网上抄的公式
    x = 16 * math.sin(t) ** 3
    y = (13 * math.cos(t) - 5 * math.cos(2 * t)
         - 2 * math.cos(3 * t) - math.cos(4 * t))
    return x, y


def main():
    root = tk.Tk()
    root.withdraw()  # 主窗口藏起来

    screen_w = root.winfo_screenwidth()
    screen_h = root.winfo_screenheight()
    scale = min(screen_w, screen_h) / 40  # 缩放到屏幕上
    win_w, win_h = 150, 60

    windows = []

    def close_all(_event=None):
        for w in windows:
            try:
                w.destroy()
            except tk.TclError:
                pass
        root.destroy()

    for i in range(WINDOW_COUNT):
        t = 2 * math.pi * i / WINDOW_COUNT
        x, y = heart_point(t)
        # 屏幕的 y 是向下的，取个反，再挪到中间
        px = int(screen_w / 2 + x * scale - win_w / 2)
        py = int(screen_h / 2 - y * scale - win_h / 2)

        win = tk.Toplevel(root)
        win.title("❤")
        win.geometry(f"{win_w}x{win_h}+{px}+{py}")
        win.configure(bg=random.choice(COLORS))
        win.attributes("-topmost", True)
        label = tk.Label(win, text=random.choice(MESSAGES),
                         bg=win["bg"], font=("Arial", 12))
        label.pack(expand=True)
        win.protocol("WM_DELETE_WINDOW", close_all)
        win.bind("<Escape>", close_all)
        windows.append(win)

    root.mainloop()


if __name__ == "__main__":
    main()
