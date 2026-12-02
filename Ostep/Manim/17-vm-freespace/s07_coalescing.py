import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403


class S07Coalescing(Ep17Scene):
    def construct(self):
        stu, prof = self.world("curious", "thinking")
        s, labs, fl, ties, mb, p = build_s06_end()
        self.add(s, s.used, labs, fl, ties, mb, p)
        self.solid(VGroup(s, s.used, mb))
        # S07.1
        with self.narrate("Splitting cuts chunks up. So something must glue them back together. Back to the original heap: free "
                          "ten, used ten, free ten."):
            self.wait(2.6)
            self.play(FadeOut(mb), FadeOut(p), run_time=0.5)
            self.play(fl.node(1).retext("addr 20", "len 10"), Transform(ties[1], fs_tie(fl.node(1), s.hole_bottom(20, 30))),
                      labs[2].animate.move_to(s.label_point(20, 30)), run_time=0.7)
        # S07.2
        y = s.row.cells[0].get_y()
        walls = VGroup(*[Line(P3(s.row.boundary_x(b), y - 0.25), P3(s.row.boundary_x(b), y + 0.25)).set_stroke(MEM_COLOR, 5)
                         for b in (10, 20)])
        self.allow_overlap(walls, s, "chunk boundaries drawn on the strip")
        free_lab = region_label(s, 10, 20, "free")
        with self.narrate("Now the program frees the middle chunk."):
            self.play(free_block(s.used), Transform(labs[1], free_lab), run_time=0.7)
            self.play(Create(walls), run_time=0.5)
        # S07.3
        fl3 = fl.layout_for([("addr 10", "len 10"), ("addr 0", "len 10"), ("addr 20", "len 10")])
        ties3 = ties_for(s, fl3, [(10, 20), (0, 10), (20, 30)])
        with self.narrate("If the library simply adds it to the list, we get three entries: ten bytes at ten, ten bytes at zero, "
                          "ten bytes at twenty."):
            self.play(FadeOut(ties), run_time=0.3)
            self.play(fl.relayout(fl3, {0: 1, 1: 2}), run_time=1.0)
            self.play(Create(ties3), run_time=0.8)
        self.remove(fl)
        self.add(fl3)
        # S07.4
        self.say("But the whole heap is free now. All thirty bytes.", stu.change("confused"))
        # S07.5
        req = VGroup(*[Square(s.row.cw - 0.05).set_fill(MINT, 0.85).set_stroke(outline_of(MINT), 2) for _ in range(20)])
        req.arrange(RIGHT, buff=0.05)
        hy = 2.05
        cx0 = (s.row.cell_center(0)[0] + s.row.cell_center(19)[0]) / 2
        cx1 = (s.row.cell_center(10)[0] + s.row.cell_center(29)[0]) / 2
        req.move_to(P3(cx0, hy))
        self.allow_overlap(req, VGroup(s, labs, walls), "the request is tried against the holes")
        with self.narrate("And yet a request for twenty fails. The list says: three chunks of ten. A simple scan never sees "
                          "anything bigger."):
            self.play(prof.change("worried"), FadeIn(req, shift=DOWN * 0.1), run_time=0.6)
            self.play(req.animate.move_to(P3(cx0, y)), run_time=0.4)
            self.play(Indicate(walls[0], color=RED, scale_factor=1.3), req.animate.set_fill(RED, 0.6), run_time=0.5)
            self.play(req.animate.move_to(P3(cx1, hy)).set_fill(MINT, 0.85), run_time=0.5)
            self.play(req.animate.move_to(P3(cx1, y)), run_time=0.4)
            self.play(Indicate(walls[1], color=RED, scale_factor=1.3), req.animate.set_fill(RED, 0.6), run_time=0.5)
            self.play(FadeOut(req, shift=UP * 0.3), run_time=0.4)
        # S07.6
        glow = SurroundingRectangle(VGroup(*s.row.cells[10:20]), color=CPU_COLOR, buff=0.02, stroke_width=3)
        self.allow_overlap(glow, s, "highlight on the freed chunk")
        la = Arrow(P3(s.row.boundary_x(10) + 0.4, y + 0.0), P3(s.row.boundary_x(10) - 0.4, y), buff=0, stroke_width=4,
                   tip_length=0.14).set_color(CPU_COLOR)
        ra = Arrow(P3(s.row.boundary_x(20) - 0.4, y), P3(s.row.boundary_x(20) + 0.4, y), buff=0, stroke_width=4,
                   tip_length=0.14).set_color(CPU_COLOR)
        self.allow_overlap(VGroup(la, ra), s, "arrows across the strip")
        one_lab = region_label(s, 0, 30, "free")
        fl1 = fl3.layout_for([("addr 0", "len 30")])
        tie1 = fs_tie(fl1.node(0), s.hole_bottom(0, 30))
        with self.narrate("The fix: when a chunk is freed, look at the addresses of the chunk you're returning and of the nearby "
                          "free chunks. If the new chunk sits right next to one, or two, existing free chunks, merge them into one "
                          "larger free chunk. That's coalescing."):
            self.wait(1.0)
            self.play(Create(glow), run_time=0.6)
            self.wait(2.0)
            self.play(GrowArrow(la), GrowArrow(ra), run_time=0.6)
            self.wait(2.2)
            self.play(FadeOut(VGroup(la, ra, glow)), Uncreate(walls), run_time=0.6)
            self.play(ReplacementTransform(labs, one_lab), FadeOut(ties3),
                      fl3.relayout(fl1, {0: 0, 1: 0, 2: 0}), run_time=1.0)
            self.play(Create(tie1), run_time=0.4)
            self.wait(1.4)
            self.play(self.terms.show("coalescing"))
        self.remove(fl3)
        self.add(fl1)
        # S07.7
        with self.narrate("After it, the list has one entry: thirty bytes at address zero. Exactly the heap we started with, "
                          "before any allocation."):
            self.play(prof.change("happy"), fl1.flash(0, CPU_COLOR), run_time=0.8)
            self.wait(4.0)
            self.play(FadeOut(VGroup(s, one_lab, fl1, tie1)), run_time=0.7)
