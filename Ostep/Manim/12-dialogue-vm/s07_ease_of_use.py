import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403


class S07EaseOfUse(Ep12Scene):
    def construct(self):
        stu, prof = self.world("neutral", "neutral", mode="corner")
        W = build_s06_world()
        stage = VGroup(*W.values())
        self.add(stage)
        # S07.1
        q = question_mark(0.9).move_to(P3(0, 0.4))
        self.say("Anyway, why does the OS want to provide this illusion again?", FadeOut(stage), stu.change("curious"),
                 late(0.6, GrowFromCenter(q)))
        # S07.2
        r = roomy()
        self.say("Mostly ease of use.", FadeOut(q), prof.change("explaining"), FadeIn(r), min_time=1.5)
        # S07.3
        brace = Brace(r.cells, RIGHT, buff=0.12).set_color(DIM)
        btxt = label("one big block", 20, DIM).next_to(brace, RIGHT, buff=0.1)
        with self.narrate("The OS gives each program the view that it has a large, contiguous address space "
                          "to put its code and data into."):
            for cell in r.cells:
                self.play(Indicate(cell, color=MEM_COLOR, scale_factor=1.03), run_time=0.45)
            self.play(self.terms.note("address space"), GrowFromCenter(brace), FadeIn(btxt), run_time=0.8)
        # S07.4
        spot = x_spot(r)
        x = var_box().move_to(spot + UP * 2.0)
        tick = tick_mark(0.3, GREEN_OK, 6).move_to(P3(r.get_left()[0] - 0.35, spot[1]))
        self.say('So, as a programmer, you never have to ask "where should I store this variable?"',
                 FadeIn(x), late(0.3, hop_to(x, spot, anchor="center", run_time=0.7)), late(1.1, FadeIn(tick)))
        # S07.5
        self.say("The space is large, with lots of room.",
                 Indicate(r.free, color=MEM_COLOR, scale_factor=1.0, run_time=1.2))
        # S07.6
        c = cramped()
        x2 = var_box().move_to(CRAMPED_AT + UP * 1.6)
        xm = x_mark(0.7, RED, 8).move_to(CRAMPED_AT)
        with self.narrate("Life gets much trickier if you have to squeeze everything into a small, crowded memory."):
            self.play(FadeOut(VGroup(brace, btxt, tick)), FadeIn(c), run_time=0.8)
            self.play(FadeIn(x2), run_time=0.3)
            self.play(x2.animate(rate_func=there_and_back).shift(DOWN * 0.55), run_time=0.6)
            self.play(FadeOut(x2, shift=UP * 0.2), Create(xm), stu.change("frustrated"), run_time=0.6)
