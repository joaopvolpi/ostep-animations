import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403
from s09_overflow import build_s09_end  # noqa: E402

SRC = 'int *p = malloc(4 * sizeof(int));\nprintf("%d\\n", p[0]);'


class S10Uninit(Ep14Scene):
    def construct(self):
        stu, prof = self.world("sad", "worried")
        d = self.desk
        parts = build_s09_end(d)
        ch, rest = parts[0], VGroup(*parts[1:])
        self.own(rest)
        self.add(ch, rest)
        # S10.1
        cw = code(SRC, font_size=16)
        p = box_at(d, 0, "p", GOLD)
        blk = heap_block(d.heap, 0, 4, GOLD)
        ghosts = VGroup(*[mono_text(t, 16, DIM).move_to(blk.squares[i]) for i, t in enumerate(("7f", "3a", "00", "c1"))])
        ar = arrow(p, blk)
        self.own(p, blk, ghosts, ar)
        self.say("Third: you call malloc() correctly, but forget to put values in.", FadeOut(rest),
                 late(0.4, ch.swap_to(3, "uninitialized read")), late(0.8, FadeIn(VGroup(cw, p, blk, ghosts, ar))),
                 prof.change("explaining"), stu.change("confused"))
        # S10.2
        bar = cw.add_bar(CPU_COLOR, line=2)
        term = small_term()
        fly = ghosts[0].copy()
        with self.narrate("Later, the program does an uninitialized read: it reads whatever happened to be on the heap."):
            self.play(FadeIn(bar), FadeIn(term), self.terms.note("uninitialized read"), run_time=0.8)
            self.play(fly.animate.move_to(term.get_center()), run_time=0.8)
            self.remove(fly)
            self.play(term.print("32570"), run_time=0.4)
        # S10.3
        with self.narrate("If you're lucky, it's zero. If you're not, it's something random, and harmful."):
            self.wait(1.8)
            self.play(term.print("-1164"), run_time=0.4)
            self.wait(0.8)
            self.play(FadeOut(VGroup(cw, bar, p, blk, ghosts, ar, term)), run_time=0.7)
