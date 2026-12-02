import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403


def braces_for(bar, split):
    cells = bar.cells
    vb = Brace(VGroup(*cells[:split]), DOWN, buff=0.06).set_color(VPN_COLOR)
    ob = Brace(VGroup(*cells[split:]), DOWN, buff=0.06).set_color(OFFSET_TINT)
    vl = label(f"VPN · {split} bits", 18, VPN_COLOR).next_to(vb, DOWN, buff=0.06)
    ol = label(f"offset · {32 - split} bits", 18, TEXT).next_to(ob, DOWN, buff=0.06)
    return VGroup(vb, vl, ob, ol)


class S04BiggerPages(Ep20Scene):
    def construct(self):
        stu, prof = self.world("frustrated", "explaining")
        bar = BitChip("0" * 32, split=20, cell=0.225, show_braces=False, font_size=11).move_to(P3(-0.8, 1.95))
        br = braces_for(bar, 20)
        col = Rectangle(width=0.8, height=3.0).set_fill(mix(CORAL, BG, 0.8), 1).set_stroke(CORAL, 2.5)
        col.move_to(P3(-3.6, 0.95), aligned_edge=UP)
        lines = VGroup(*[Line(col.get_left() + DOWN * 0, col.get_right()).set_stroke(DIM, 1) for _ in range(9)])
        for k, ln in enumerate(lines):
            ln.move_to(P3(-3.6, col.get_top()[1] - 0.3 * (k + 1)))
        colg = VGroup(col, lines)
        cl = MathTex(r"2^{20}\ \text{PTEs}\cdot 4\,\text{MB}", font_size=26).next_to(col, RIGHT, buff=0.2).align_to(col, UP)
        # S04.1
        self.say("Easy. Fewer pages means fewer entries. Make the pages bigger!", stu.change("excited"),
                 FadeIn(bar), late(0.4, FadeIn(br)), late(0.8, FadeIn(colg)), late(1.0, FadeIn(cl)))
        # S04.2
        bar2 = BitChip("0" * 32, split=18, cell=0.225, show_braces=False, font_size=11).move_to(bar)
        br2 = braces_for(bar2, 18)
        self.say("Let's try it. Same thirty-two bit space, but sixteen-kilobyte pages. The offset grows to fourteen bits, the VPN shrinks to eighteen bits.",
                 prof.change("happy"), late(4.5, AnimationGroup(Transform(bar, bar2), Transform(br, br2), run_time=1.2)))
        # S04.3
        col2 = col.copy().stretch_to_fit_height(0.75).align_to(col, UP)
        cl2 = MathTex(r"2^{18}\ \text{PTEs}\cdot 1\,\text{MB}", font_size=26).move_to(cl, aligned_edge=LEFT)
        self.say("Two to the eighteen entries, four bytes each: one megabyte per page table.",
                 late(1.5, AnimationGroup(Transform(col, col2), FadeOut(VGroup(*lines[2:])), run_time=1.0)),
                 late(1.8, TransformMatchingTex(cl, cl2)))
        # S04.4
        d4 = label("÷ 4", 28, GREEN_OK, weight=BOLD).next_to(col2, DOWN, buff=0.25)
        self.say("Four times smaller!", stu.change("excited"), FadeIn(d4, scale=1.3), min_time=1.4)
        # S04.5
        dimmed = VGroup(bar, br, col, lines[:2], cl2, d4)
        self.say("Exactly as much as the page grew. Pages four times bigger, table four times smaller. But here's the bill.",
                 prof.change("explaining"), late(4.0, dimmed.animate(run_time=0.6).set_opacity(0.4)))
        # S04.6
        frames = VGroup()
        for x in (-0.3, 1.0, 2.3):
            fr = Rectangle(width=1.1, height=1.5).set_fill(BG, 1).set_stroke(MEM_COLOR, 2.5).move_to(P3(x, -0.35))
            used = Rectangle(width=1.1, height=0.28).set_fill(MEM_COLOR, 0.75).set_stroke(width=0).move_to(fr.get_top(), aligned_edge=UP)
            h = hatch_rect(1.06, 1.18, spacing=0.12, stroke_width=1.0, fill=BG).move_to(fr.get_bottom() + UP * 0.61)
            frames.add(VGroup(fr, h, used))
        self.say("Programs allocate pages, and then use only little bits and pieces of each one. With big pages, each page holds more space nobody uses.",
                 LaggedStart(*[FadeIn(f[0]) for f in frames], lag_ratio=0.3, run_time=1.2),
                 late(1.5, LaggedStart(*[AnimationGroup(GrowFromEdge(f[2], UP), FadeIn(f[1])) for f in frames], lag_ratio=0.3, run_time=1.5)))
        # S04.7
        un = label("unused inside each page", 20, DIM).next_to(frames, DOWN, buff=0.2)
        b = bill(0)
        self.allow_overlap(b, None, "the bill card sits alone at the right; its paper redraws under its own lines")
        self.say("That's our old enemy from episode fifteen, internal fragmentation: waste inside the unit of allocation. Memory fills up with half-empty big pages.",
                 FadeIn(un), late(2.0, b.slide_in()), late(3.0, b.add_line(BILL_LINES[0])))
        # S04.8
        sm = label("4 KB (x86) · 8 KB (SPARC)", 20, TEXT).move_to(P3(-0.6, -2.35))
        self.say("That's why most systems stick to small pages in the common case: four kilobytes on x86, eight on SPARC.",
                 late(1.5, FadeIn(sm)))
        # S04.9
        self.play(FadeOut(VGroup(dimmed, frames, un, sm)), b.slide_out(), run_time=0.6)
        self.beat(0.2)
