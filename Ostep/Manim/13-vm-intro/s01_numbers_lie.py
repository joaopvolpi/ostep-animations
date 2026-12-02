import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403


class S01NumbersLie(Ep13Scene):
    def construct(self):
        self.world(hosts=False, badge=False)
        badge = SectionBadge(BADGE_TEXT, accent=VIRT)
        cw = CodeWalker(VA_SRC, font_size=18).move_to(TERM_AT)
        bar = cw.add_bar(CPU_COLOR, line=4)
        # S01.1
        self.say("Write a tiny C program.", Write(badge), FadeIn(cw), min_time=1.8)
        # S01.2
        with self.narrate("Print the address of main. Print the address of a variable on the stack. "
                          "Print a pointer you got from malloc."):
            self.play(FadeIn(bar), run_time=0.4)
            self.wait(1.2)
            self.play(cw.move_bar(0, 7), run_time=0.5)
            self.wait(1.8)
            self.play(cw.move_bar(0, 5), run_time=0.5)
            self.wait(1.0)
        # S01.3
        term, lines, cracks, st = build_s01_end()
        term_empty = Terminal(width=7.6, height=2.4, font_size=22, prompt="$").move_to(TERM_AT)
        with self.narrate("Run it, and out come three big, strange numbers."):
            self.play(FadeOut(cw), FadeOut(bar), run_time=0.5)
            self.play(FadeIn(term_empty), run_time=0.4)
            self.play(term_empty.type("./va"), run_time=0.8)
            for t in VA_LINES:
                self.play(term_empty.print(t), run_time=0.35)
        lines = term_empty.lines[1:]
        cracks = VGroup(*[crack(l, t) for l, t in zip(lines, VA_LINES)])
        self.allow_overlap(cracks, None, "cracks run across the numbers on purpose")
        # S01.4
        self.say("Here is a secret. None of those numbers is real.",
                 AnimationGroup(*[Create(c) for c in cracks], lag_ratio=0.5, run_time=1.8))
        # S01.5
        st = stamp("FICTION").move_to(term_empty.get_right() + LEFT * 1.4 + DOWN * 0.15)
        self.allow_overlap(st, None, "the stamp is slapped onto the terminal")
        self.say("Every address you have ever printed from a program is a fiction, a story the operating system tells your program.",
                 late(1.5, GrowFromCenter(st, rate_func=rush_from)))
        self.beat(1.0)
