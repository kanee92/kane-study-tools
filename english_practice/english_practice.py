# 英语翻译练习。随机抽一句中文，自己先译，再看参考。
# 句子都在 SENTENCES 里，想加就往后加。

import random

# (中文, 参考译文)。都是些常考的句型
SENTENCES = [
    ("随着科技的发展，人们的生活方式发生了很大变化。",
     "With the development of science and technology, people's way of life has changed a lot."),
    ("这座桥建于二十世纪九十年代。",
     "This bridge was built in the 1990s."),
    ("与去年相比，今年参加活动的人数增加了近三成。",
     "Compared with last year, the number of participants this year has increased by nearly 30 percent."),
    ("众所周知，读书能开阔眼界。",
     "As is known to all, reading can broaden our horizons."),
    ("只有坚持练习，才能真正掌握一门语言。",
     "Only by practicing consistently can we truly master a language."),
    ("他花了三年时间才完成这项研究。",
     "It took him three years to complete this research."),
    ("越来越多的人开始重视健康。",
     "More and more people are beginning to attach importance to health."),
    ("这本书不仅有趣，而且很有教育意义。",
     "This book is not only interesting but also educational."),
    ("如果天气允许，我们明天去爬山。",
     "If the weather permits, we will go hiking tomorrow."),
    ("他一到家就开始写作业。",
     "As soon as he got home, he started doing his homework."),
    ("这个问题值得我们认真思考。",
     "This problem is worth thinking about carefully."),
    ("她是班里最努力的学生之一。",
     "She is one of the most hardworking students in the class."),
    ("我们应该充分利用课余时间。",
     "We should make full use of our spare time."),
    ("由于下雨，比赛被推迟了。",
     "Due to the rain, the match was postponed."),
    ("他太累了，以至于一躺下就睡着了。",
     "He was so tired that he fell asleep as soon as he lay down."),
    ("保护环境是每个人的责任。",
     "Protecting the environment is everyone's responsibility."),
    ("这座城市以其悠久的历史而闻名。",
     "This city is famous for its long history."),
    ("无论遇到什么困难，都不要轻易放弃。",
     "No matter what difficulties you meet, don't give up easily."),
    ("他的建议对我帮助很大。",
     "His advice is of great help to me."),
    ("学习英语需要耐心和毅力。",
     "Learning English requires patience and perseverance."),
]


def main():
    print(f"共 {len(SENTENCES)} 句，随机练习。输入 q 退出。")
    done = 0
    while True:
        zh, en = random.choice(SENTENCES)
        print(f"\n中文：{zh}")
        answer = input("你的译文（直接回车看参考，q 退出）：").strip()
        if answer.lower() == "q":
            break
        print(f"参考：{en}")
        done += 1
    print(f"本次练了 {done} 句。")


if __name__ == "__main__":
    main()
