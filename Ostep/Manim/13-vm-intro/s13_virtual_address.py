import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403


class S13VirtualAddress(Ep13Scene):
    def construct(self):
        stu, prof = self.world("surprised", "explaining", strip=True)
        a, ph, cpu, pa, ld = build_s13_stage()
        self.solid(a, ph)
        # S13.1
        self.say("Here is what that means in practice. Process A runs a load from address zero.",
                 stu.change("curious"), late(0.5, AnimationGroup(FadeIn(a), FadeIn(ph), FadeIn(cpu), FadeIn(pa))),
                 late(2.5, Write(ld)))
        # S13.2
        la = load_arrow(ld, a)
        with self.narrate("We call this a virtual address. It is what the program sees."):
            self.play(self.terms.show("virtual address"))
            self.play(GrowArrow(la), run_time=0.7)
        # S13.3
        so = ph.slice_of("OS")
        bad = DashedLine(ld.get_right() + RIGHT * 0.05, so.get_left() + LEFT * 0.75, dash_length=0.1).set_stroke(DIM, 3)
        bad.add_tip(tip_length=0.16)
        bad.set_color(DIM)
        xm = x_mark(0.3, RED, 6).move_to(bad.get_center())
        self.say("But the data isn't at physical address zero. That's where the OS lives.",
                 Create(bad), late(1.2, Create(xm)), late(1.6, glow(ph, "OS")))
        # S13.4
        gears = GearPair(radius=0.6).scale(0.5).move_to(GEAR13_AT)
        tr = translation_arrow(a, ph, gears)
        self.say("The OS, together with some help from the hardware, makes sure the load goes to physical address three hundred "
                 "and twenty kilobytes, where A really is.",
                 FadeOut(bad), FadeOut(xm), late(0.8, Succession(FadeIn(gears, run_time=0.4), gears.spin(3 * PI / 2, run_time=2.4))),
                 late(1.5, Create(tr[0], run_time=0.8)), late(3.2, GrowArrow(tr[1], run_time=0.8)),
                 late(4.5, glow(ph, "A")))
