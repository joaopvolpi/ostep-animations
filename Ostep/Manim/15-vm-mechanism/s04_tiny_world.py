import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403


class S04TinyWorld(Ep15Scene):
    def construct(self):
        stu, prof = self.world("curious", "proud")
        # S04.1
        self.say("To make this concrete we need a tiny program and a tiny world. First, the world.", prof.change("explaining"))
        # S04.2
        ys = (1.2, 0.3, -0.6)
        locks = VGroup(*[Padlock(size=0.4).move_to(P3(-3.6, y)) for y in ys])
        self.say("We'll make three simplifying assumptions, and the book is honest about it: they're almost laughable. "
                 "We'll relax them one by one in the next episodes.", late(1.0, LaggedStart(*[FadeIn(l, scale=0.6) for l in locks], lag_ratio=0.3)))
        names = ("contiguous", "smaller than memory", "all the same size")
        labs = VGroup(*[label(n, 24).next_to(l, RIGHT, buff=0.35) for n, l in zip(names, locks)])
        # S04.3 - S04.5
        self.say("The address space is placed in physical memory contiguously.", late(1.8, Write(labs[0])))
        self.say("It is smaller than physical memory.", late(0.3, Write(labs[1])))
        self.say("And every address space is exactly the same size.", late(0.8, Write(labs[2])))
        # S04.6
        self.say("Go ahead, laugh. It'll be the OS laughing at you later, when you try to understand TLBs. That's just how the OS rolls.",
                 prof.change("worried"), stu.change("excited"), late(3.0, FadeOut(VGroup(locks, labs))))
