import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403


class S14Example(Ep20Scene):
    def construct(self):
        stu, prof = self.world("curious", "explaining")
        col = fig204()
        self.solid(col)
        # S14.1
        self.say("Let's make it concrete, with the book's numbers. A tiny address space of sixteen kilobytes, with sixty-four-byte pages.",
                 late(1.0, AnimationGroup(FadeIn(col.rows), FadeIn(col.labs), run_time=1.0)))
        # S14.2
        b, vpn, off = bar14()
        self.say("That's a fourteen-bit virtual address: eight bits of VPN, and six bits of offset.",
                 FadeIn(b), late(1.5, AnimationGroup(GrowFromCenter(vpn.brace), FadeIn(vpn.label))),
                 late(2.8, AnimationGroup(GrowFromCenter(off.brace), FadeIn(off.label))))
        # S14.3
        filled = fig204(filled=True)
        steps = []
        for k, (_, kind) in enumerate(FIG204):
            steps.append(AnimationGroup(Transform(col.rows[k], filled.rows[k]), FadeIn(col.names[k])))
        order = [0, 1, 4, 5, 11, 12, 2, 3, 6, 7, 8, 9, 10]
        self.say("Virtual pages zero and one hold code. Pages four and five, the heap. Pages two hundred fifty-four and two hundred fifty-five, the stack. Everything else is unused.",
                 late(0.5, AnimationGroup(steps[0], steps[1])), late(2.8, AnimationGroup(steps[4], steps[5])),
                 late(4.6, AnimationGroup(steps[11], steps[12])),
                 late(8.0, AnimationGroup(*[steps[k] for k in (2, 3, 6, 7, 8, 9, 10)], run_time=0.8)))
        # S14.4
        slab = Rectangle(width=1.0, height=2.6).set_fill(mix(CORAL, BG, 0.8), 1).set_stroke(CORAL, 2.5).move_to(P3(2.6, -0.3))
        sl = MathTex(r"2^8 = 256\ \text{PTEs}", r"\times 4\,\text{B} = 1\,\text{KB}", font_size=26).arrange(DOWN, buff=0.1)
        sl.next_to(slab, RIGHT, buff=0.25)
        self.say("A linear table would have two to the eight, two hundred fifty-six entries, four bytes each: one kilobyte.",
                 late(1.0, GrowFromEdge(slab, UP)), late(1.6, Write(sl[0])), late(4.0, Write(sl[1])))
        # S14.5
        tiles, cap = tile_grid()
        self.say("Chop it into sixty-four-byte pages, and you get sixteen pages of page table, each holding sixteen entries.",
                 late(1.5, AnimationGroup(ReplacementTransform(slab, tiles), FadeOut(sl), run_time=1.4)), late(3.2, FadeIn(cap)))
