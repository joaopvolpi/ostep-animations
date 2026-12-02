import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403


class S17Isolation(Ep13Scene):
    def construct(self):
        stu, prof = self.world("curious", "explaining", strip=True)
        rings, done = build_rings(2)
        self.add(rings, done)
        # S17.1
        ic, lb = ring_icon(2), ring_label(2)
        self.say("Goal three is where we started: protection.", FadeIn(ic), FadeIn(lb))
        # S17.2
        cs = VGroup(*[cocoon(n, x) for n, x in zip("ABC", COCOON_X)])
        osb = os_block()
        self.say("The OS must protect processes from each other, and itself from them.", FadeIn(cs), FadeIn(osb))
        # S17.3
        b = cs[1].proc
        start = b.get_left() + UP * 0.1
        r1 = Arrow(start, cs[0].frame.get_right() + RIGHT * 0.02 + UP * 0.1, buff=0, stroke_width=5, tip_length=0.16).set_color(COL["B"])
        r2 = Arrow(b.get_bottom() + RIGHT * 0.25, cs[1].frame.get_bottom() + DOWN * 0.02 + RIGHT * 0.25, buff=0,
                   stroke_width=5, tip_length=0.16).set_color(COL["B"])
        with self.narrate("When a process does a load, a store, or an instruction fetch, it must not be able to touch anything "
                          "outside its own address space."):
            self.wait(1.0)
            self.play(GrowArrow(r1), run_time=0.6)
            self.play(FadeOut(r1, shift=RIGHT * 0.3), Indicate(cs[0].frame, color=COL["A"], scale_factor=1.0), run_time=0.6)
            self.wait(0.6)
            self.play(GrowArrow(r2), run_time=0.6)
            self.play(FadeOut(r2, shift=UP * 0.2), Indicate(osb, color=KERNEL_COLOR, scale_factor=1.0), run_time=0.6)
        # S17.4
        self.say("That gives us a principle we'll use all through the book: isolation.", late(2.6, self.terms.note("isolation")),
                 *[c.frame.animate.set_stroke(width=7) for c in cs])
        # S17.5
        self.say("If two things are properly isolated, one can fail without hurting the other.", late(1.5, cs[0].proc.change("zombie")),
                 stu.change("neutral"))
        # S17.6
        self.say("Each process should run in its own little cocoon, safe from faulty or malicious neighbors.",
                 *[Indicate(c.frame, color=c.frame.get_stroke_color(), scale_factor=1.04) for c in cs],
                 late(2.5, GrowFromCenter(ring_tick(2))))
