import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403


class S10Multilevel(Ep20Scene):
    def construct(self):
        stu, prof = self.world("curious", "thinking")
        t = linear10()
        self.solid(t)
        # S10.1
        self.say("A different approach doesn't rely on segments at all. It attacks the problem directly: how do we get rid of all those invalid entries, instead of keeping them all in memory?",
                 late(0.6, FadeIn(t, shift=UP * 0.2, run_time=1.2)))
        # S10.2
        x0, x1 = t.get_left()[0] - 0.1, t.get_right()[0] + 0.1
        cuts = VGroup()
        for r in (3, 7, 11):
            y = (t.row_center(r)[1] + t.row_center(r + 1)[1]) / 2
            cuts.add(DashedLine(P3(x0, y), P3(x1, y), dash_length=0.08).set_stroke(TEXT, 2.5))
        plabs = VGroup()
        for k in range(4):
            y = (t.row_center(4 * k)[1] + t.row_center(4 * k + 3)[1]) / 2
            plabs.add(mono(f"PFN {201 + k}", 14, DIM).move_to(P3(t.get_right()[0] + 0.55, y)))
        self.say("Here's the idea. Chop the linear page table into page-sized pieces.",
                 late(1.2, AnimationGroup(LaggedStart(*[Create(c) for c in cuts], lag_ratio=0.3), FadeIn(plabs), run_time=1.2)))
        # S10.3
        xs = VGroup(*[x_mark(0.45).move_to(P3(t.get_center()[0], (t.row_center(4 * k)[1] + t.row_center(4 * k + 3)[1]) / 2))
                      for k in (1, 2)])
        self.allow_overlap(xs, t, "the x marks cross out the empty pieces")
        mids = VGroup(*[VGroup(*t.cells[r]) for r in range(4, 12)])
        p1, p2 = piece(0, P201_AT), piece(3, P204_AT)
        src1 = VGroup(*[m for r in range(0, 4) for m in (*t.cells[r], *t.texts[r])]).copy()
        src2 = VGroup(*[m for r in range(12, 16) for m in (*t.cells[r], *t.texts[r])]).copy()
        self.say("Now, if an entire page of the page table holds nothing but invalid entries, don't allocate that page at all.",
                 late(1.5, Indicate(mids, color=RED, scale_factor=1.0)), late(2.5, FadeIn(xs, scale=1.3)),
                 late(3.5, AnimationGroup(ReplacementTransform(src1, p1), ReplacementTransform(src2, p2), run_time=1.4)))
        # S10.4
        self.say("But then how does the hardware know which pieces exist and where they are?", stu.change("confused"))
        # S10.5
        d = directory10()
        self.say("With a new structure on top, a small table of contents for the page table.",
                 prof.change("explaining"), late(1.2, FadeIn(d, shift=DOWN * 0.2)))
        self.say("It's called the page directory.", self.terms.show("page directory"))
        # S10.6
        ar = dir_arrows(d, p1, p2)
        self.say("The page directory has one entry per page of the page table. Each entry says either 'this piece of the page table lives in this physical page',",
                 late(3.0, LaggedStart(*[GrowArrow(a) for a in ar], lag_ratio=0.4, run_time=1.2)),
                 late(3.2, AnimationGroup(d.light(0), d.light(3))))
        # S10.7
        na = na_tags()
        self.say("or 'this whole piece holds no valid entries'.",
                 d.table.unhighlight_row(0), d.table.unhighlight_row(3),
                 late(0.3, Indicate(VGroup(*d.table.cells[1], *d.table.texts[1], *d.table.cells[2], *d.table.texts[2]), color=DIM, scale_factor=1.0)), late(0.8, FadeIn(na)))
        # S10.8
        self.say("The result is a tree, and so this is called a multi-level page table.",
                 FadeOut(VGroup(t, cuts, plabs, xs)), late(1.0, self.terms.show("multi-level page table")))
        self.say("It works so well that modern systems, x86 among them, use it.")
