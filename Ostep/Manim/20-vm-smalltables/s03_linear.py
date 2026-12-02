import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403

USED = {0: "code", 1: "code", 4: "heap", 5: "heap", 14: "stack", 15: "stack"}


class S03Linear(Ep20Scene):
    def construct(self):
        stu, prof = self.world("curious", "explaining")
        t = PageTable([("", "", "")] * 16, columns=("PFN", "valid", "prot"), row_h=0.25, font_size=14,
                      col_widths=[0.8, 0.8, 0.9])
        t.move_to(P3(-0.6, -0.15))
        vl = VGroup(*[mono(str(v), 13, DIM).next_to(t.row_left(v), LEFT, buff=0.12) for v in range(16)])
        vh = label("VPN", 16, DIM).next_to(vl, UP, buff=0.12).align_to(vl, RIGHT)
        a = PagedAddressSpace(n_pages=16, page_bytes=1024, color=MEM_COLOR, width=0.9, page_h=0.25, addresses=False,
                              page_labels=False, font_size=14)
        a.shift(P3(2.6 - a.cells.get_center()[0], t.row_center(0)[1] - a.page_center(0)[1]))
        for i in range(16):
            if i in USED:
                a.cells[i].set_fill(seg_shade(USED[i]), 1)
            else:
                a.cells[i].set_fill(opacity=0)
                a.hatches[i].set_stroke(opacity=0.5)
        ah = label("virtual pages", 18, DIM).next_to(a, UP, buff=0.12)
        th = label("page table", 18, DIM).next_to(t, UP, buff=0.12)
        everything = VGroup(t, vl, vh, a, ah, th)
        # S03.1
        self.say("Before we fix it, let's be sure we understand the problem. Understand the problem first, and the solution often follows by itself.",
                 prof.change("thinking"), late(0.6, FadeIn(VGroup(t, vl, vh, th))), late(1.2, FadeIn(VGroup(a, ah))))
        # S03.2
        bar = SurroundingRectangle(t.row_bgs[0], buff=0.02).set_stroke(CPU_COLOR, 3)
        guide = DashedLine(t.row_bgs[0].get_right(), a.cells[0].get_left(), dash_length=0.06).set_stroke(CPU_COLOR, 2)
        with self.narrate("A linear page table is just an array. Entry zero describes virtual page zero, entry one describes virtual page one, all the way up to the last virtual page."):
            self.play(FadeIn(bar), Create(guide), run_time=0.5)
            for r in range(1, 16):
                nb = SurroundingRectangle(t.row_bgs[r], buff=0.02).set_stroke(CPU_COLOR, 3)
                ng = DashedLine(t.row_bgs[r].get_right(), a.cells[r].get_left(), dash_length=0.06).set_stroke(CPU_COLOR, 2)
                self.play(Transform(bar, nb), Transform(guide, ng), run_time=0.45 if r in (1, 2) else 0.22)
            self.play(FadeOut(bar), FadeOut(guide), run_time=0.4)
        # S03.3
        greys = [r for r in range(16) if r not in USED]
        self.say("Every virtual page gets an entry, used or not. The array has to exist in full, for every process, the moment the process exists.",
                 LaggedStart(*[t.invalidate(r, run_time=0.4) for r in greys], lag_ratio=0.15, run_time=2.4),
                 late(5.0, Indicate(t, color=TEXT, scale_factor=1.03)))
        # S03.4
        self.say("Even for pages the program never touches?", stu.change("frustrated"),
                 late(1.0, AnimationGroup(*[Indicate(VGroup(*t.cells[r]), color=RED, scale_factor=1.0) for r in greys])))
        self.say("Even those. Hold that thought. It's the whole episode.", prof.change("explaining"),
                 late(2.2, FadeOut(everything, run_time=0.7)))
