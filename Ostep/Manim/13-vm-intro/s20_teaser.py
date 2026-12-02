import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403


class S20Teaser(Ep13Scene):
    def construct(self):
        stu, prof = self.world("neutral", "neutral")
        head, rl, icons = build_recap()
        self.add(head, rl, icons)
        a = address_space_16kb(owner_color=COL["A"], addresses=False).scale(0.6).move_to(P3(0.9, 1.1))
        self.solid(a)
        # S20.1
        with self.narrate("So my program thinks it has a big private memory. But how does it ask for more? "
                          "Where does malloc() get it?"):
            self.play(FadeOut(VGroup(head, rl, icons)), *host_mode_anims(stu, prof, "dialogue", run_time=0.8))
            self.play(stu.change("curious"), FadeIn(a), run_time=0.7)
            self.wait(1.5)
            self.play(a.grow_heap(0.25), run_time=0.8)
            self.play(stu.says(mono_text("malloc(?)", 26, BG), max_width=3.0), run_time=0.8)
        # S20.2
        self.say("That's the next question. How a program talks to this memory: malloc() and free(), and the mistakes "
                 "that come with them.", prof.change("happy"))
        # S20.3
        dot = Dot(radius=0.1, color=VIRT)
        nxt = Text("Next: 14 · Interlude: Memory API", font_size=40, color=TEXT)
        card = VGroup(dot, nxt).arrange(RIGHT, buff=0.3).move_to(ORIGIN)
        with self.narrate("And after that, the real trick: how a virtual address becomes a physical one."):
            self.wait(1.5)
            self.play(FadeOut(VGroup(a, stu.bubble, stu, prof, self.badge)), run_time=0.6)
            self.play(FadeIn(card), run_time=0.6)
        self.wait(2.0)
