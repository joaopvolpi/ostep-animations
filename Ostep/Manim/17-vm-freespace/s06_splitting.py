import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403


class S06Splitting(Ep17Scene):
    def construct(self):
        stu, prof = self.world("curious", "explaining")
        s, labs, fl, ties = build_s05_end()
        self.add(s, s.used, labs, fl, ties)
        self.solid(VGroup(s, s.used))
        # S06.1
        hole = SurroundingRectangle(VGroup(*s.row.cells[20:30]), color=CPU_COLOR, buff=0.02, stroke_width=3)
        x21 = s.row.boundary_x(21)
        cut = Line(P3(x21, 0.75), P3(x21, 1.25)).set_stroke(CPU_COLOR, 4)
        self.allow_overlap(VGroup(hole, cut), s, "highlights on the strip")
        with self.narrate("Say the program asks for a single byte. The allocator finds a free chunk that can satisfy the request, "
                          "and cuts it in two."):
            self.wait(1.2)
            self.play(Create(hole), fl.flash(1, CPU_COLOR), run_time=0.8)
            self.wait(1.4)
            self.play(Create(cut), run_time=0.4)
            self.play(FadeOut(cut), FadeOut(hole), run_time=0.4)
        # S06.2
        mb = mint_byte(s)
        self.allow_overlap(mb, s, "block over its cell")
        self.say("The first piece goes to the caller. The second stays on the list. That's called splitting.",
                 FadeIn(mb, scale=0.6), late(3.6, self.terms.note("splitting")))
        # S06.3
        p = ptr20(s)
        self.say("If it picks the second chunk, malloc returns twenty, the address of the one-byte region.",
                 late(1.2, FadeIn(p[0])), late(1.4, GrowArrow(p[1])))
        # S06.4
        new_tie = fs_tie(fl.node(1), s.hole_bottom(21, 30))
        with self.narrate("And the list barely changes: the free chunk now starts at twenty-one, and it is nine bytes long."):
            self.wait(1.6)
            self.play(fl.node(1).retext("addr 21", "len 10"), run_time=0.5)
            self.play(Transform(ties[1], new_tie), labs[2].animate.move_to(s.label_point(21, 30)), run_time=0.5)
            self.wait(0.6)
            self.play(fl.node(1).retext("addr 21", "len 9"), run_time=0.5)
        # S06.5
        self.say("For now we're pretending there's no bookkeeping in the heap at all. That's unrealistic, and we'll fix it in "
                 "a minute.", prof.change("thinking"))
