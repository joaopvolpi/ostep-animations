import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403


class S06Illusion(Ep12Scene):
    def construct(self):
        stu, prof = self.world("neutral", "explaining", mode="corner")
        a, mem, pc, arrow, lab = build_s05_end()
        self.add(a, mem, pc, arrow, lab)
        W = build_s06_world()
        split, procs, bars, tags, gears, mem6, arrows = (W[k] for k in ("split", "procs", "bars", "tags", "gears", "mem", "arrows"))
        self.allow_overlap(gears, split.divider, "gears sit on the divider: the translation box")
        for ar in arrows:
            self.allow_overlap(ar, gears, "arrows run into the gears")
            self.allow_overlap(ar, split.divider, "arrows cross the split")
        self.allow_overlap(mem, mem, "cells of one memory column touch")
        # S06.1
        plain = real_memory(at=MEM6_AT, height=3.0, width=1.4)
        self.say("The OS is just providing an illusion.", Transform(mem, plain), FadeOut(VGroup(pc, arrow, lab)), split.draw(),
                 a.animate.scale(0.5).move_to(procs[0].get_center()))
        # S06.2
        b, c = procs[1], procs[2]
        with self.narrate("Each process thinks it has its own large, private memory."):
            self.play(FadeIn(b), FadeIn(c), *[GrowFromEdge(bar, LEFT) for bar in bars], run_time=1.0)
            fills = VGroup(*[bar[0] for bar in bars])
            self.play(fills.animate.set_fill(opacity=0.55), run_time=0.5)
            self.play(fills.animate.set_fill(opacity=0.28), run_time=0.5)
        # S06.3
        self.say("And with some hardware help,", Succession(FadeIn(gears, run_time=0.4), gears.spin(3 * PI / 4, run_time=1.2)), prof.change("explaining"))
        # S06.4
        white = VGroup(*[vtag(y) for y in ROWS])
        self.say("the OS turns those pretend addresses into real",
                 Succession(AnimationGroup(*[Write(t) for t in white], run_time=0.8),
                            AnimationGroup(*[Transform(w, t) for w, t in zip(white, tags)], run_time=0.6)))
        # S06.5
        fill_anims = [mem.fill_cell(i, COL[n], 0.6) for n, i in zip("ABC", TARGET_CELLS)]
        self.say("physical addresses,", self.terms.note("physical address"),
                 AnimationGroup(*[Create(ar) for ar in arrows], lag_ratio=0.3, run_time=1.5),
                 late(1.2, AnimationGroup(*fill_anims)), gears.spin(3 * PI / 4, run_time=1.5), min_time=2.0)
        # S06.6
        self.say("so it can find the data.",
                 AnimationGroup(*[Indicate(mem.cells[i], color=TEXT, scale_factor=1.0) for i in TARGET_CELLS],
                                lag_ratio=0.5, run_time=1.5))
        self.beat(0.5)
        # S06.7
        mumble = Text("every address is virtual...", font_size=16, color=DIM, slant=ITALIC)
        mumble.move_to(P3(-6.6, -3.78), aligned_edge=LEFT)
        self.say("Every address from a user program is virtual. Every address from a user program is virtual. Every...",
                 stu.change("confused", look_at=DL * 10), FadeIn(mumble, shift=RIGHT * 0.2))
        # S06.8
        self.say("What are you mumbling about?", prof.change("neutral", look_at=stu))
        # S06.9
        self.say("Oh, nothing.", FadeOut(mumble), stu.change("neutral", look_at=prof), min_time=1.2)
        self.beat(0.5)
