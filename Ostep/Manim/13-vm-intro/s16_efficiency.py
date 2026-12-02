import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403


class S16Efficiency(Ep13Scene):
    def construct(self):
        stu, prof = self.world("confused", "explaining", strip=True)
        rings, done = build_rings(1)
        a, pane, ph = build_s15_end()
        self.add(rings, done, a, pane, ph)
        self.solid(ph)
        # S16.1
        ic, lb = ring_icon(1), ring_label(1)
        self.say("Goal two: efficiency.", FadeOut(VGroup(a, pane, ph)), self.terms.note("efficiency"),
                 FadeIn(ic), FadeIn(lb), stu.change("curious"), min_time=1.6)
        # S16.2
        g = SpeedGauge(value=0.1, width=2.0, height=0.25, font_size=20).move_to(P3(-2.4, 0.8))
        gl = label("fast", 20, DIM).next_to(g.track, UP, buff=0.15)
        bt, lt = g.value_targets(0.9)
        self.say("Virtualization should be as fast as possible: not making programs run much slower.",
                 FadeIn(g), FadeIn(gl), late(0.8, AnimationGroup(Transform(g.bar, bt), Transform(g.label, lt), run_time=1.2)))
        # S16.3
        m = Memory(cells=6, width=0.9, height=2.2, addresses=False).move_to(P3(2.4, 0.5))
        sliver = Rectangle(width=0.9, height=0.14).set_fill(KERNEL_COLOR, 0.9).set_stroke(width=0).move_to(m.get_top() + DOWN * 0.07)
        sl = label("bookkeeping", 18, DIM).next_to(sliver, LEFT, buff=0.2)
        small = VGroup(m, sliver, sl)
        self.solid(m)
        self.allow_overlap(sliver, m, "the sliver is part of the column")
        self.say("And as small as possible: not using too much memory for the structures that make virtualization work.",
                 FadeIn(small), late(1.2, Indicate(sliver, color=KERNEL_COLOR, scale_factor=1.0)))
        # S16.4
        tag = ep_tag("TLB → Ep. 19").next_to(g.label, DOWN, buff=0.3)
        self.say("To be fast, the OS will lean on hardware, including something called a TLB. We'll get there.",
                 late(1.5, FadeIn(tag, shift=UP * 0.2)))
        # S16.5
        self.play(GrowFromCenter(ring_tick(1)), FadeOut(VGroup(g, gl, small, tag)), run_time=0.8)
        self.beat(0.3)
