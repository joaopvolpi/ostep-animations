import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403


class S05FreeList(Ep17Scene):
    def construct(self):
        stu, prof = self.world("curious", "explaining")
        s, labs, fl, ties = build_s05_end()
        self.solid(VGroup(s, s.used))
        # S05.1
        self.say("So, back to the thirty-byte heap. What does its free list look like?",
                 FadeIn(VGroup(s, s.used, labs)))
        # S05.2
        self.say("Two entries. One says: a free chunk at address zero, ten bytes long.",
                 FadeIn(fl.head), GrowArrow(fl.arrows[0]), late(0.5, GrowFromCenter(fl.node(0))), late(1.3, Create(ties[0])))
        # S05.3
        with self.narrate("The other: a free chunk at address twenty, also ten bytes long. A head pointer to the first, and the "
                          "last one points to null."):
            self.play(GrowArrow(fl.arrows[1]), GrowFromCenter(fl.node(1)), late(0.6, Create(ties[1])), run_time=1.2)
            self.play(GrowArrow(fl.arrows[2]), FadeIn(fl.null), run_time=0.6)
            self.wait(1.4)
            self.play(Indicate(fl.head, color=CPU_COLOR), run_time=0.8)
            self.wait(1.2)
            self.play(Indicate(fl.null, color=CPU_COLOR), run_time=0.8)
        # S05.4
        c = chip("malloc(12)").move_to(P3(0, 2.05))
        dot, scan = fl.scan_dot(run_time=1.4)
        with self.narrate("A request for more than ten bytes fails: it returns null."):
            self.play(FadeIn(c, shift=DOWN * 0.1), run_time=0.5)
            self.add(dot)
            self.play(scan, late(0.45, fl.flash(0, RED)), late(0.85, fl.flash(1, RED)), late(1.3, Indicate(fl.null, color=RED)))
        # S05.5
        self.say("A request for exactly ten is easy: either chunk will do.", retext_chip(c, "malloc(10)"),
                 late(0.6, fl.flash(0, GREEN_OK)), late(0.6, fl.flash(1, GREEN_OK)))
        # S05.6
        with self.narrate("But what about a request for less than ten?"):
            self.play(retext_chip(c, "malloc(1)?"), stu.change("curious"), run_time=0.6)
            self.wait(0.8)
            self.play(FadeOut(c), run_time=0.4)
