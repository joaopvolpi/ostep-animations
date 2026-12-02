import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403


def warn_tag(text, icon):
    t = Text(text, font_size=20, color=TEXT)
    g = VGroup(icon, t).arrange(RIGHT, buff=0.15)
    box = SurroundingRectangle(g, buff=0.12, corner_radius=0.08).set_stroke(KERNEL_COLOR, 2.5).set_fill(CARD_FILL, 1)
    return VGroup(box, g)


class S15BigPicture(Ep18Scene):
    def construct(self):
        stu, prof = self.world("surprised", "happy")
        h1 = label("what the process sees", 18, DIM).move_to(P3(-4.0, 2.2))
        h2 = label("what really happens", 18, DIM).move_to(P3(1.3, 2.2))
        div = DashedLine(P3(-2.3, 2.4), P3(-2.3, -1.2), dash_length=0.1).set_stroke(DIM, 1.5)
        a = as4(P3(-4.0, 0.2))
        m = phys8(at=P3(3.2, 0.3))
        t = table_a(P3(-0.6, 0.2))
        self.solid(a, m, t)
        # S15.1
        self.say("Step back. Paging cuts address spaces into pages and memory into frames of one size.",
                 FadeIn(VGroup(h1, h2)), Create(div), late(0.8, FadeIn(a)), late(1.4, FadeIn(m)))
        # S15.2
        self.say("So there's no external fragmentation, and it's flexible: sparse address spaces cost nothing for their empty pages.",
                 late(1.0, LaggedStart(*[m.highlight_frame(i, color=MEM_COLOR) for i in (1, 4, 6)], lag_ratio=0.3, run_time=1.4)))
        # S15.3
        with self.narrate("A per-process page table records where each page went. The hardware splits every address, looks up the "
                          "page number, and keeps the offset."):
            self.play(FadeIn(t), run_time=0.6)
            self.wait(1.0)
            for vp in (1, 3):
                pf = PLACE[vp]
                a1 = Arrow(a.cells[vp].get_right(), t.row_bgs[vp].get_left(), buff=0.06, stroke_width=3, tip_length=0.12, color=CORAL)
                a2 = Arrow(t.row_bgs[vp].get_right(), m.cells[pf].get_left(), buff=0.06, stroke_width=3, tip_length=0.12, color=MEM_COLOR)
                self.allow_overlap(a2, m, "the arrow reaches its frame across the address column")
                self.allow_overlap(a1, div, "the arrow crosses the divider")
                self.play(GrowArrow(a1), t.highlight_row(vp), run_time=0.6)
                self.play(GrowArrow(a2), m.highlight_frame(pf, color=CORAL), run_time=0.6)
                self.play(FadeOut(a1), FadeOut(a2), t.unhighlight_row(vp), run_time=0.4)
        # S15.4
        big = warn_tag("too big", mini_tower(0.4, 0.16)).move_to(P3(-0.9, -2.0))
        self.say("But we've uncovered two real problems. Done naively, page tables take up too much memory,",
                 prof.change("worried"), late(2.4, FadeIn(big, shift=DOWN * 0.2)))
        # S15.5
        slow = warn_tag("too slow", Text("× 2", font_size=20, color=KERNEL_COLOR)).move_to(P3(1.9, -2.0))
        self.say("and every reference costs an extra trip to memory.", late(0.8, FadeIn(slow, shift=DOWN * 0.2)))
        # S15.6
        with self.narrate("Paging is a great idea that, so far, is too big and too slow."):
            self.play(stu.change("sad"), run_time=0.5)
            self.wait(2.2)
            self.play(FadeOut(VGroup(h1, h2, div, a, m, t, big, slow)), run_time=0.7)
