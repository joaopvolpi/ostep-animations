import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403


class S07Hybrid(Ep20Scene):
    def construct(self):
        stu, prof = self.world("sad", "worried")
        a, labs = as16_end()
        t, vl = table6()
        self.solid(a)
        self.add(a, labs, t, vl)
        # S07.1
        gap_a = DashedVMobject(SurroundingRectangle(VGroup(a.cells[5], a.cells[13]), buff=0.04), num_dashes=40).set_stroke(DIM, 2)
        gap_t = DashedVMobject(SurroundingRectangle(VGroup(t.row_bgs[5], t.row_bgs[13]), buff=0.04), num_dashes=50).set_stroke(DIM, 2)
        self.say("Most of those invalid entries sit in one place: the big gap between the heap and the stack. We've met that gap before.",
                 late(1.0, AnimationGroup(Create(gap_a), Create(gap_t), run_time=1.2)))
        # S07.2
        uc = used_cells(a)
        frames_end = seg_frames(a).shift(LEFT * 0.3)
        self.say("Segmentation! It never stored the gap at all.", stu.change("curious"),
                 late(0.6, AnimationGroup(uc.animate.shift(LEFT * 0.3), labs.animate.shift(LEFT * 0.3), run_time=0.8)),
                 late(1.3, Create(frames_end)))
        # S07.3
        tip = TipCard("Two good, opposing ideas? Combine them.", title="TIP: USE HYBRIDS", width=3.8, font_size=22).move_to(P3(-1.05, 1.25))
        self.say("Right. When you have two good but different ideas, always see whether you can combine them into something with the best of both. That's a hybrid.",
                 prof.change("proud"), late(1.5, tip.slide_in()), late(7.5, self.terms.note("hybrid")))
        self.say("Why eat just chocolate or just peanut butter, when you can have a peanut butter cup?")
        # S07.4
        mt = label("Multics · Jack Dennis", 22, TEXT).move_to(P3(-1.05, 1.25))
        self.say("Years ago, Jack Dennis had exactly this idea while building the Multics system: combine paging and segmentation to cut the memory cost of page tables.",
                 tip.slide_out(), late(0.7, FadeIn(mt)))
        # S07.5
        self.remove(t)
        row_g = {r: VGroup(*t.cells[r], *t.texts[r]) for r in range(16)}
        self.add(t.header, *row_g.values())
        segs = seg_tables7()
        src = {"code": [0], "heap": [4], "stack": [14, 15]}
        moves = []
        for g in segs:
            rows = VGroup(*[row_g[r] for r in src[g.name]])
            moves.append(ReplacementTransform(rows, g.ft))
            moves.append(FadeIn(g.lab))
        greys = [r for r in range(16) if r not in (0, 4, 14, 15)]
        grey_rows = VGroup(*[row_g[r] for r in greys])
        self.say("Instead of one page table for the whole address space, have one page table per segment. Here: three of them, for code, heap and stack.",
                 FadeOut(VGroup(mt, gap_a, gap_t)),
                 late(1.5, AnimationGroup(FadeOut(grey_rows, scale=0.6), FadeOut(VGroup(t.header, vl)), *moves, run_time=1.4)),
                 late(4.5, Indicate(VGroup(*[a.cells[i] for i in range(5, 14)]), color=DIM, scale_factor=1.0)))
