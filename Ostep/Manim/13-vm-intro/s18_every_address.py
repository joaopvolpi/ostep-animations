import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403


class S18EveryAddress(Ep13Scene):
    def construct(self):
        stu, prof = self.world("neutral", "explaining", strip=True)
        rings, done = build_rings(3)
        cs, osb = build_s17_end()
        old = VGroup(rings, done, cs, osb)
        self.add(old)
        term, lines, a, arrows, stamps = build_s18_stage()
        self.solid(a)
        for s in stamps:
            self.allow_overlap(s, None, "a stamp sits on its line on purpose")
        # S18.1
        self.say("Back to the program from the start.", FadeOut(old), FadeOut(self.strip), late(0.6, FadeIn(term)))
        # S18.2
        with self.narrate("Here are the three addresses it printed on a 64-bit Mac. Code: 0x1095afe50. "
                          "Heap: 0x1096008c0. Stack: 0x7fff691aea64."):
            self.wait(2.6)
            for l in lines:
                self.play(Indicate(l, color=CPU_COLOR, scale_factor=1.05), run_time=0.8)
                self.wait(0.9)
        # S18.3
        self.say("Look at the order. Code comes first. Then the heap.", FadeIn(a),
                 late(1.0, GrowArrow(arrows[0])), late(2.2, GrowArrow(arrows[1])))
        # S18.4
        self.say("And the stack is all the way at the other end of this big virtual space, just like our picture.",
                 late(1.0, GrowArrow(arrows[2])))
        # S18.5
        self.say("And now you know the twist. All of them are virtual addresses.",
                 late(1.2, AnimationGroup(*[GrowFromCenter(s) for s in stamps], lag_ratio=0.4)))
        # S18.6
        self.say("If you can print it, it's virtual.", prof.change("proud"), min_time=1.8)
        # S18.7
        self.say("Only the OS, with the hardware, knows where the bytes really are. So never forget: an address your program "
                 "shows you is an illusion of how things are laid out in memory.",
                 late(2.0, ring_around(a, run_time=1.2)))
        self.beat(1.0)
