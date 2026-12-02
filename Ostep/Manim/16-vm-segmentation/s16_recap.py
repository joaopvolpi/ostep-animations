import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403


class S16Recap(Ep16Scene):
    def construct(self):
        stu, prof = self.world("sad", "thinking")
        head, lines, icons = build_recap()
        for ic in icons:
            self.solid(ic)
        # S16.1
        self.say("So, today:", FadeOut(self.strip, run_time=0.5), Write(head, run_time=0.6),
                 stu.change("neutral"), late(0.3, prof.change("neutral")), min_time=1.4)
        texts = ("Segmentation: one base and bounds per segment, so only the used parts of an address space take physical memory.",
                 "Translation: the top bits pick the segment, the rest is the offset; check the offset against the bounds, add the base. "
                 "The stack uses a negative offset.",
                 "Extra bits: grows-positive for the stack, protection bits for sharing code.",
                 "The OS saves segment registers at a context switch, grows segments with sbrk, and fights external fragmentation.")
        # S16.2 - S16.5
        for ln, ic, t in zip(lines, icons, texts):
            self.say(t, FadeIn(ln, shift=RIGHT * 0.15), late(0.4, FadeIn(ic, scale=0.8)))
