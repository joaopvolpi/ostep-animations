import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403

BAR_Y = -0.95
CHUNKS = {"20": (-3.6, -2.6), "10": (-1.2, -0.7), "30": (1.2, 2.7)}


def memory_bar():
    base = Rectangle(width=8.0, height=0.35).set_fill(CORAL, 0.55).set_stroke(outline_of(CORAL), 2).move_to(P3(0, BAR_Y))
    holes = {}
    for k, (a, b) in CHUNKS.items():
        h = hatch_rect(b - a, 0.31, color=DIM, spacing=0.1, stroke_width=1.0, fill=BG).move_to(P3((a + b) / 2, BAR_Y))
        fr = Rectangle(width=b - a, height=0.35).set_stroke(MEM_COLOR, 2.5).move_to(h)
        holes[k] = VGroup(h, fr)
    return base, holes


def tie_to(node, hole):
    return DashedLine(node.get_bottom() + DOWN * 0.04, hole.get_top() + UP * 0.04, dash_length=0.08).set_stroke(DIM, 1.8)


class S14FirstNext(Ep17Scene):
    def construct(self):
        stu, prof = self.world("bored", "explaining")
        pl, c, tag, xm = build_s13_end()
        self.add(pl, c, tag, xm)
        # S14.1
        self.say("Both of them read the entire list. Every time?", FadeOut(VGroup(tag, xm)), late(0.4, pl.node(1).retext("30")),
                 min_time=2.4)
        # S14.2
        ring = fs_scan_ring(0.52).move_to(pl.node(0))
        with self.narrate("Then don't. First fit: walk the list and take the first chunk that's big enough."):
            self.play(prof.change("happy"), self.terms.note("first fit"), run_time=0.7)
            self.play(FadeIn(ring), run_time=0.3)
            self.play(pl.flash(0, RED, run_time=0.4))
            self.play(ring.animate.move_to(pl.node(1)), run_time=0.4)
            self.play(pl.flash(1, GREEN_OK, run_time=0.4), pl.node(2).animate.set_opacity(0.4), run_time=0.5)
        # S14.3
        piece = mono_text("15", 22, MINT).move_to(pl.node(1))
        self.allow_overlap(piece, None, "a value flying to the request")
        crowded = pl.layout_for(["3", "2", "10", "15", "20"], spacing=1.6)
        back = crowded.layout_for(["10", "15", "20"], spacing=2.1)
        with self.narrate("In our example, first fit also picks thirty, the same result as worst fit. The difference is the "
                          "search: first fit stops as soon as it finds one. That's speed. The downside: the beginning of the list "
                          "slowly fills with small leftover pieces."):
            self.add(piece)
            self.play(piece.animate.move_to(c.get_center()).set_opacity(0), pl.node(1).retext("15"), run_time=0.8)
            self.remove(piece)
            self.wait(2.4)
            self.play(FadeOut(ring), pl.node(2).animate.set_opacity(1.0), run_time=0.5)
            self.wait(1.6)
            self.play(pl.relayout(crowded, {0: 2, 1: 3, 2: 4}), run_time=1.0)
            self.remove(pl)
            self.add(crowded)
            self.wait(1.2)
            self.play(crowded.relayout(back, {2: 0, 3: 1, 4: 2}), run_time=0.9)
            self.remove(crowded)
            self.add(back)
            self.play(back.node(1).retext("30"), run_time=0.4)
        pl = back
        # S14.4
        base, holes = memory_bar()
        bar = VGroup(base, *holes.values())
        self.solid(bar)
        ties = VGroup(*[tie_to(pl.node(i), holes[v]) for i, v in enumerate(("10", "30", "20"))])
        sorted_pl = pl.layout_for(["20", "10", "30"])
        ties_sorted = VGroup(*[tie_to(sorted_pl.node(i), holes[v]) for i, v in enumerate(("20", "10", "30"))])
        with self.narrate("So the order of the list matters. One approach is address-based ordering: keep the list sorted by "
                          "address."):
            self.play(FadeOut(c), stu.change("curious"), FadeIn(bar), run_time=0.7)
            self.play(Create(ties), run_time=0.8)
            self.play(self.terms.note("address-based ordering"), run_time=0.7)
            self.wait(1.0)
            self.play(pl.relayout(sorted_pl, {0: 1, 1: 2, 2: 0}), Transform(ties, ties_sorted), run_time=1.2)
        self.remove(pl)
        self.add(sorted_pl)
        pl = sorted_pl
        # S14.5
        self.say("Then neighbours in memory are neighbours in the list, coalescing becomes easier, and fragmentation tends to "
                 "drop.", late(0.5, Indicate(VGroup(holes["20"], pl.node(0)), color=CPU_COLOR, scale_factor=1.05)),
                 late(1.6, Indicate(VGroup(holes["10"], pl.node(1)), color=CPU_COLOR, scale_factor=1.05)),
                 late(2.7, Indicate(VGroup(holes["30"], pl.node(2)), color=CPU_COLOR, scale_factor=1.05)))
        # S14.6
        bm = bookmark_glyph(0.35).move_to(pl.node(1).get_top() + UP * 0.32)
        ring = fs_scan_ring(0.52).move_to(pl.node(1))
        with self.narrate("Next fit is a small twist. Instead of starting every search at the beginning, keep a pointer to where "
                          "you stopped last time, and continue from there. The searches spread through the whole list, and the "
                          "front doesn't get splintered. Performance is about the same as first fit."):
            self.play(self.terms.note("next fit"), run_time=0.7)
            self.wait(2.4)
            self.play(FadeIn(bm, shift=DOWN * 0.2), run_time=0.5)
            self.wait(1.4)
            self.play(FadeIn(ring), run_time=0.3)
            self.play(ring.animate.move_to(pl.node(2)), bm.animate.move_to(pl.node(2).get_top() + UP * 0.32), run_time=0.7)
            self.wait(2.0)
            self.play(FadeOut(ring), run_time=0.4)
        # S14.7
        self.wait(0.5)
        self.play(FadeOut(VGroup(pl, bar, ties, bm)), run_time=0.6)
