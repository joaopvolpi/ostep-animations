import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403

X9 = -3.4


class S09HybridBill(Ep20Scene):
    def construct(self):
        stu, prof = self.world("curious", "happy")
        segs = seg_tables8()
        self.add(*segs)
        b = bill(1)
        self.allow_overlap(b, None, "the bill card sits alone at the right; its paper redraws under its own lines")
        # S09.1
        self.say("Unallocated pages between stack and heap no longer take up space in a page table. A real saving. But look at the bill.",
                 AnimationGroup(*[g.animate.shift(RIGHT * (X9 - SEG_X8)) for g in segs], run_time=1.0), late(4.5, b.slide_in()))
        # S09.2
        self.say("First, we still need segmentation, and segmentation isn't as flexible as we'd like. It assumes a certain shape of address space.",
                 prof.change("thinking"), late(1.5, LaggedStart(*[Indicate(g.ft, color=CPU_COLOR, scale_factor=1.03) for g in segs], lag_ratio=0.4, run_time=2.4)))
        # S09.3
        heap6 = seg_table("heap", [(23, 1, "rw-"), (None, 0, "-"), (None, 0, "-"), (None, 0, "-"), (None, 0, "-"), (24, 1, "rw-")],
                          X9, SEG8_SPEC[1][2], title_side=RIGHT)
        stack_dy = (heap6.ft.frame.get_bottom()[1] - 0.15) - segs[2].ft.frame.get_top()[1]
        self.say("A large heap that's only sparsely used still gets a long page table full of invalid entries.",
                 late(1.0, AnimationGroup(segs[2].animate.shift(UP * stack_dy), ReplacementTransform(segs[1], heap6), run_time=1.2)),
                 late(3.0, b.add_line(BILL_LINES[1])))
        segs[1] = heap6
        # S09.4
        ph = PagedPhysMem(n_frames=8, frame_bytes=4096, width=1.1, frame_h=0.5, reserved={}, addresses=False, frame_labels=False)
        ph.move_to(P3(1.4, 0.05))
        for k in (0, 2, 3, 5, 7):
            ph.place_now(k, "used", GREY)
        self.solid(ph)
        code_bar = Rectangle(width=1.0, height=0.4).set_fill(seg_outline("code"), 0.9).set_stroke(TEXT, 1.5)
        code_bar.move_to(segs[0].ft.get_center())
        heap_bar = Rectangle(width=1.0, height=0.8).set_fill(seg_outline("heap"), 0.9).set_stroke(TEXT, 1.5)
        heap_bar.move_to(segs[1].ft.get_center())
        with self.narrate("Second, external fragmentation is back. Memory is mostly managed in page-sized units, but page tables can now be any number of entries long."):
            self.play(FadeIn(ph), run_time=0.6)
            self.wait(2.5)
            self.play(FadeIn(code_bar), run_time=0.3)
            self.play(code_bar.animate.move_to(ph.frame_center(1)), run_time=1.0)
            self.play(FadeIn(heap_bar), run_time=0.3)
            self.play(heap_bar.animate.move_to(ph.frame_center(4) + LEFT * 1.0), run_time=0.9)
            self.play(Indicate(ph.cells[4], color=RED, scale_factor=1.0), heap_bar.animate.shift(LEFT * 0.4), run_time=0.5)
            self.play(FadeOut(heap_bar), run_time=0.3)
        # S09.5
        tag = ep_tag("→ Ep. 17").move_to(P3(5.0, -0.15))
        self.say("Finding a free spot for each one is the old free-space problem of episode seventeen all over again.",
                 b.add_line(BILL_LINES[2]), late(1.0, FadeIn(tag)))
        # S09.6
        self.say("So people kept looking.", FadeOut(VGroup(*segs, ph, code_bar, tag)), b.slide_out(), min_time=1.4)
