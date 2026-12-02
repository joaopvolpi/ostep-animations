import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403

MECH = ("splitting", "coalescing", "headers", "list inside free space")
POL = ("best / worst fit", "first / next fit", "segregated lists, slabs", "buddy allocator")
ITEM_Y = (1.1, 0.5, -0.1, -0.7)


class S18BigPicture(Ep17Scene):
    def construct(self):
        stu, prof = self.world("curious", "explaining")
        g = GearPair(radius=0.28)
        h1 = VGroup(g, label("mechanism", 26)).arrange(RIGHT, buff=0.25).move_to(P3(-3.0, 1.9))
        sp = Spotlight(height=0.6, spread=0.22)
        h2 = VGroup(sp, label("policy", 26)).arrange(RIGHT, buff=0.25).move_to(P3(3.0, 1.9))
        left = VGroup(*[label(t, 22).move_to(P3(-4.4, y), aligned_edge=LEFT) for t, y in zip(MECH, ITEM_Y)])
        right = VGroup(*[label(t, 22).move_to(P3(1.6, y), aligned_edge=LEFT) for t, y in zip(POL, ITEM_Y)])
        # S18.1
        self.say("Step back. Every allocator has two halves.", FadeIn(h1), late(0.6, FadeIn(h2)), min_time=2.4)
        # S18.2
        self.say("The mechanisms: splitting, coalescing, headers, and a free list that lives inside the free space.",
                 *[late(1.2 + 0.9 * i, FadeIn(m, shift=RIGHT * 0.1)) for i, m in enumerate(left)])
        # S18.3
        self.say("And the policies: best, worst, first and next fit, segregated lists and slabs, buddies.",
                 *[late(1.0 + 0.9 * i, FadeIn(m, shift=LEFT * 0.1)) for i, m in enumerate(right)])
        # S18.4
        dial = Dial(radius=0.6, label="workload").move_to(P3(0, -1.25))
        with self.narrate("Each policy trades speed against wasted space, and none is best for every workload. The more you know "
                          "about the workload, the better you can tune the allocator for it."):
            self.play(FadeIn(dial), run_time=0.6)
            for i, f in enumerate((0.2, 0.8, 0.35, 0.65)):
                self.play(dial.swing_to(f, run_time=0.6), Indicate(right[i], color=CPU_COLOR, scale_factor=1.05), run_time=0.8)
            self.play(prof.change("proud"), run_time=0.6)
            self.wait(3.0)
            self.play(FadeOut(VGroup(h1, h2, left, right, dial)), run_time=0.7)
