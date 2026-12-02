import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403


class S07Static(Ep15Scene):
    def construct(self):
        stu, prof = self.world("confused", "explaining")
        a, ph = as_a(), phys()
        self.solid(a, ph)
        self.add(a, ph)
        cw = CodeWalker("movl 0x0(%ebx), %eax", font_size=20).move_to(P3(0.6, 1.2))
        cw2 = CodeWalker("movl 0x8000(%ebx), %eax", font_size=20).move_to(P3(0.6, 1.2))
        # S07.1
        self.say("Easy. Before running, rewrite every address in the program. Add thirty-two thousand to each.",
                 stu.change("curious"), late(0.8, FadeIn(cw)))
        # S07.2
        arm = RoboticArm().scale(0.5).next_to(cw, LEFT, buff=0.3)
        self.say("Funny, that's exactly what early systems did. It's called static relocation. A piece of software, the loader, rewrites "
                 "the addresses in the executable before it runs.", prof.change("thinking"),
                 late(2.2, self.terms.note("static relocation")), late(3.0, FadeIn(arm)),
                 late(5.5, Transform(cw, cw2)))
        # S07.3
        self.say("Problem solved!", stu.change("excited"), min_time=1.4)
        # S07.4
        src = ph.slot(2)
        bad = CurvedArrow(src.get_left() + LEFT * 0.05, ph.slot(0).get_left() + LEFT * 0.05, angle=-1.2, tip_length=0.15)
        bad.set_stroke(RED, 4)
        bad.tip.set_fill(RED, 1).set_stroke(RED)
        self.say("Not quite. First, no protection. Nothing stops the program from computing a bad address, and touching another process or the OS.",
                 prof.change("worried"), late(2.5, Create(bad)), late(3.6, Indicate(VGroup(ph.cells[0], ph.texts[0]), color=RED, scale_factor=1.0)))
        # S07.5
        xm = x_mark(0.35, RED, 6).move_to(src.get_center() + RIGHT * 0.4)
        self.allow_overlap(xm, ph, "the x sits on A's slot")
        self.say("Second, once placed, the address space is hard to move.",
                 Wiggle(VGroup(src, ph.texts[2]), scale_value=1.0, rotation_angle=0.02 * TAU), late(1.0, Create(xm)))
        # S07.6
        self.say("We want hardware to do this at run time.", FadeOut(VGroup(cw, arm, bad, xm)))
