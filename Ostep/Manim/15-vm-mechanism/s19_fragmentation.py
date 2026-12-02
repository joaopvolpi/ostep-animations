import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403


class S19Fragmentation(Ep15Scene):
    def construct(self):
        stu, prof = self.world("neutral", "explaining")
        ph = physical_64kb().move_to(P3(-3.0, 0.4))
        zoom = address_space_16kb(owner_color=CORAL, addresses=False).scale(0.8).move_to(P3(2.0, 0.5))
        self.solid(ph, zoom)
        slot = ph.slot(2)
        wedge = VGroup(DashedLine(slot.get_corner(UR), zoom.cells.get_corner(UL), dash_length=0.08).set_stroke(DIM, 1.5),
                       DashedLine(slot.get_corner(DR), zoom.cells.get_corner(DL), dash_length=0.08).set_stroke(DIM, 1.5))
        # S19.1
        self.say("Of course, there's a catch. Look at the slot of process A, thirty-two to forty-eight kilobytes.",
                 FadeIn(ph), late(2.5, Indicate(VGroup(slot, ph.texts[2]), color=TEXT, scale_factor=1.0)))
        # S19.2
        self.say("The code and heap are at the top. The stack is at the bottom.", Create(wedge),
                 late(0.4, FadeIn(zoom, scale=0.4)))
        # S19.3
        br = Brace(zoom.free, RIGHT, buff=0.1).set_color(DIM)
        bl = label("allocated, unused", 18, DIM).next_to(br, RIGHT, buff=0.1)
        self.say("In between: free space the process isn't using, but that nobody else can use either. It's inside the slot we allocated.",
                 late(0.8, Indicate(VGroup(zoom.free, zoom.hatch), color=CPU_COLOR, scale_factor=1.0)), late(2.0, GrowFromCenter(br)),
                 late(2.3, FadeIn(bl)))
        # S19.4
        self.say("This waste is called internal fragmentation: space inside an allocated unit that goes unused.",
                 self.terms.show("internal fragmentation"))
        # S19.5
        c = proc("C", "ready", 0.5)
        place_on(c, P3(0.2, 1.8))
        tgt = zoom.free.get_center()
        self.allow_overlap(c, zoom, "C tries to hop into the slot")
        self.allow_bounce(c, "C hops toward the slot and is turned away")
        self.say("Physical memory may have room for more processes, but we only offer fixed-size slots.",
                 late(1.5, Succession(FadeIn(c, run_time=0.3), hop_to(c, tgt + LEFT * 1.1, squash=0, run_time=0.6),
                                      hop_to(c, P3(0.2, 1.8), squash=0, run_time=0.5), FadeOut(c, run_time=0.3))))
        # S19.6
        self.say("So most of the slot is air?", stu.change("sad"), min_time=1.6)
        # S19.7
        self.say("Most of it. We need something more flexible.", prof.change("thinking"),
                 late(1.2, FadeOut(VGroup(ph, wedge, zoom, br, bl))))
