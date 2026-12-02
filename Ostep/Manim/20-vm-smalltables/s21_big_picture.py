import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403


class S21BigPicture(Ep20Scene):
    def construct(self):
        stu, prof = self.world("confused", "explaining")
        axis = DoubleArrow(P3(-4.6, 0.3), P3(4.6, 0.3), buff=0, stroke_width=4, tip_length=0.22).set_color(DIM)
        le = label("small table · slower miss", 20, DIM).move_to(P3(-3.0, -0.3))
        ri = label("big table · faster miss", 20, DIM).move_to(P3(3.0, -0.3))
        glyphs = [mini_inverted(0.8), mini_tree(0.8), mini_segments(0.8), mini_linear(0.8)]
        names = ["inverted", "multi-level", "hybrid", "linear"]
        items = VGroup()
        for g, n, x in zip(glyphs, names, (-3.4, -1.1, 1.1, 3.4)):
            g.move_to(P3(x, 1.65))
            t = label(n, 18, TEXT).move_to(P3(x, 0.95))
            items.add(VGroup(g, t))
        # S21.1
        self.say("Step back. Real page tables aren't necessarily simple arrays. They're data structures, built to trade time against space.",
                 GrowFromCenter(axis), late(0.6, FadeIn(VGroup(le, ri))),
                 late(1.5, LaggedStart(*[FadeIn(i, shift=UP * 0.2) for i in items], lag_ratio=0.4, run_time=2.4)))
        # S21.2
        mk = Triangle().scale(0.12).rotate(PI).set_fill(CPU_COLOR, 1).set_stroke(width=0).move_to(P3(4.2, 0.55))
        self.say("The bigger the table, the faster a TLB miss can be serviced. The smaller the table, the slower. And the right choice depends on the machine.",
                 FadeIn(mk), late(3.5, mk.animate(run_time=2.0).move_to(P3(-4.2, 0.55))))
        # S21.3
        with self.narrate("A memory-constrained system wants small tables. A system with plenty of memory, running programs that use lots of pages, might choose a bigger table that speeds up misses."):
            self.play(mk.animate.move_to(P3(-2.3, 0.55)), Indicate(items[0], color=CPU_COLOR, scale_factor=1.06),
                      Indicate(items[1], color=CPU_COLOR, scale_factor=1.06), run_time=1.4)
            self.wait(1.4)
            self.play(mk.animate.move_to(P3(3.4, 0.55)), run_time=1.4)
            self.play(Indicate(items[3], color=CPU_COLOR, scale_factor=1.06), run_time=0.9)
        # S21.4
        self.say("And when the OS handles TLB misses in software, the whole space of data structures is open. To the operating-system innovator. That's you.",
                 late(4.0, stu.change("excited")), late(5.5, FadeOut(VGroup(axis, le, ri, items, mk, self.strip), run_time=0.8)))
