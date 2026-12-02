import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403


class S05TimeSharing(Ep13Scene):
    def construct(self):
        stu, prof = self.world("neutral", "explaining")
        stage = VGroup(*build_s04_end())
        self.add(stage)
        # S05.1
        self.say("Then people wanted more.", FadeOut(stage), min_time=1.5)
        # S05.2
        cards = punch_cards_icon(5, 0.9).move_to(P3(-2.8, 0.5))
        clk = ClockIcon(radius=0.35).next_to(cards, RIGHT, buff=0.5)
        self.say("Programmers were tired of waiting hours between debug cycles.", FadeIn(cards), FadeIn(clk),
                 late(0.5, clk.spin(3, run_time=2.0)), stu.change("bored"))
        # S05.3
        desks = build_s05_end()
        mid = desks[1]
        self.say("They wanted to sit at the machine and get an answer now.", FadeOut(cards), FadeOut(clk),
                 late(0.5, FadeIn(mid[0])), late(1.4, GrowFromCenter(mid[1])), stu.change("excited"))
        # S05.4
        side = [desks[0], desks[2]]
        starts = [d.copy().move_to(mid) for d in side]
        self.say("This is time sharing: many users, each wanting an interactive, timely response.",
                 late(0.8, self.terms.note("time sharing")),
                 *[late(1.4, Transform(s, d, run_time=0.9)) for s, d in zip(starts, side)])
        self.remove(*starts)
        self.add(*side)
        # S05.5
        ticks = [d[1] for d in desks]
        self.say("So run one program for a while, then switch to the next one. We already know how to switch the CPU. "
                 "What's the catch?", stu.change("curious"),
                 Succession(*[Indicate(t, color=GREEN_OK, scale_factor=1.4, run_time=0.6) for t in ticks]))
