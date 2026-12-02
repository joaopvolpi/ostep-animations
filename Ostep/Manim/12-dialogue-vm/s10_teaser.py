import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403


class S10Teaser(Ep12Scene):
    def construct(self):
        stu, prof = self.world("neutral", "neutral", mode="corner")
        head, lines, icons = build_recap()
        self.add(head, lines, icons)
        # S10.1
        a_s = address_space_16kb(addresses=False, width=1.2, height=2.6, translucent=True).move_to(P3(0, 0.8))
        q = question_mark(0.7).move_to(P3(1.2, 1.7))
        with self.narrate("So what does one of these private memories actually look like?"):
            self.play(FadeOut(VGroup(head, lines, icons)), *host_mode_anims(stu, prof, "dialogue", run_time=0.8))
            self.play(stu.change("curious"), FadeIn(a_s), GrowFromCenter(q), run_time=0.7)
            self.play(a_s.cells.animate(rate_func=there_and_back).set_stroke(opacity=1.0), run_time=0.8)
        # S10.2
        dot = Dot(radius=0.1, color=VIRT)
        nxt = Text("Next: 13 · Address Spaces", font_size=40, color=TEXT)
        card = VGroup(dot, nxt).arrange(RIGHT, buff=0.3).move_to(ORIGIN)
        with self.narrate("Let's find out. Next time: address spaces."):
            self.play(prof.change("happy"), run_time=0.6)
            self.wait(0.6)
            self.play(FadeOut(VGroup(a_s, q, stu, prof, self.badge)), run_time=0.6)
            self.play(FadeIn(card), run_time=0.6)
        self.wait(2.0)
