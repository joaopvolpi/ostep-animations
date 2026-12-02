import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403


def counter_parts():
    parts = VGroup(*[label(s, 22) for s in ("free:", "8", "+ 8", "+ 8", "= 24KB")]).arrange(RIGHT, buff=0.15)
    return parts.move_to(P3(2.4, -0.8))


class S13External(Ep16Scene):
    def construct(self):
        stu, prof = self.world("curious", "happy")
        p = phys(with26=True, heap_grown=True)
        self.add(p)
        self.solid(p)
        slots = physical_64kb(("OS", "A", "B", "C"), width=1.4, height=4.4).move_to(FRAG_AT)
        f = frag()
        self.solid(slots, f)
        # S13.1
        self.say("The third job is the hardest: managing free space. Before, every address space was the same size, "
                 "so memory was a row of identical slots.",
                 prof.change("neutral"), FadeOut(p, run_time=0.6), late(1.8, FadeIn(slots)))
        # S13.2
        self.say("Now every process has several segments, and each might be a different size.",
                 late(1.0, FadeTransform(slots, f, run_time=1.4)))
        # S13.3
        cnt = counter_parts()
        with self.narrate("Run for a while, and physical memory fills with little holes of free space. Here: sixty-four kilobytes, "
                          "the OS in the first eight, three allocated segments, and twenty-four kilobytes free, in three chunks."):
            self.wait(1.5)
            for i in range(3):
                self.play(Indicate(f.holes[i], color=CPU_COLOR, scale_factor=1.04), run_time=0.6)
            self.wait(1.4)
            self.play(Indicate(f.block("OS"), color=TEXT, scale_factor=1.04), run_time=0.6)
            self.wait(0.6)
            self.play(Indicate(VGroup(f.block("A"), f.block("B"), f.block("C")), color=TEXT, scale_factor=1.03), run_time=0.7)
            self.wait(0.6)
            for part in cnt:
                self.play(FadeIn(part, shift=UP * 0.1), run_time=0.35)
        # S13.4
        d = request_d()
        self.solid(d)
        self.say("A process asks for a twenty-kilobyte segment.", FadeIn(d, shift=LEFT * 0.2))
        # S13.5
        self.say("There are twenty-four free! Give it twenty!", stu.change("frustrated"))
        # S13.6
        home = d.get_center()
        self.mover(d)
        with self.narrate("Not contiguous. No single hole is big enough, so the request fails. That's external fragmentation: "
                          "free memory chopped into pieces too small to use."):
            for i in range(3):
                h = f.hole_rect(i)
                tgt = P3(f.outline.get_right()[0] + 0.25 + d.width / 2, h.get_top()[1] - d.height / 2)
                self.play(d.animate.move_to(tgt), run_time=0.5)
                xm = x_mark(0.3).next_to(d, RIGHT, buff=0.12)
                self.play(FadeIn(xm, scale=0.6), Indicate(h, color=RED, scale_factor=1.0), run_time=0.4)
                self.play(FadeOut(xm), run_time=0.25)
            self.play(d.animate.move_to(home), run_time=0.5)
            self.wait(1.2)
            self.play(self.terms.show("external fragmentation"))
        # S13.7
        self.say("Internal fragmentation wasted space inside an allocation. This wastes space between them.",
                 late(2.0, AnimationGroup(*[Indicate(f.holes[i], color=RED, scale_factor=1.03) for i in range(3)], lag_ratio=0.3,
                                          run_time=1.5)))
