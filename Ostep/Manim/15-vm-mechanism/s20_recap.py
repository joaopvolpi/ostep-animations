import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403


class S20Recap(Ep15Scene):
    def construct(self):
        stu, prof = self.world("sad", "thinking")
        head, lines, icons = build_recap()
        # S20.1
        self.say("So, today:", FadeOut(self.strip), stu.change("neutral"), prof.change("neutral"), late(0.4, Write(head)), min_time=1.6)
        texts = ("Address translation: the hardware turns each virtual address into a physical one, on every reference.",
                 "Base and bounds: add the base, check the bound. Fast, simple, transparent.",
                 "The hardware needs modes, registers, privileged instructions and exceptions; the OS needs a free list, a save and restore "
                 "at context switch, and exception handlers set at boot.",
                 "Protection: a process can only touch its own address space.",
                 "The cost is internal fragmentation.")
        # S20.2 - S20.6
        for t, l, ic in zip(texts, lines, icons):
            self.say(t, Write(l, run_time=1.0), FadeIn(ic, scale=0.8))
        self.beat(1.5)
