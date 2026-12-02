import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403


class S19Recap(Ep13Scene):
    def construct(self):
        stu, prof = self.world("neutral", "proud")
        term, lines, a, arrows, stamps = build_s18_stage()
        old = VGroup(term, a, arrows, stamps)
        for s in stamps:
            self.allow_overlap(s, None, "a stamp sits on its line on purpose")
        self.add(old)
        head, rl, icons = build_recap()
        # S19.1
        self.say("What do we carry out of this episode?", FadeOut(old), prof.change("neutral"), late(0.5, Write(head)))
        texts = ("One: early machines had one program in memory, and nothing to hide.",
                 "Two: sharing memory made protection a problem.",
                 "Three: the OS's answer is the address space, a private, easy picture of memory, with code, heap and stack.",
                 "Four: virtualizing memory means a virtual address is not a physical one.",
                 "Five: the goals are transparency, efficiency, and protection.")
        # S19.2 - S19.6
        for t, l, ic in zip(texts, rl, icons):
            self.say(t, Write(l, run_time=1.0), FadeIn(ic, scale=0.8))
        self.beat(1.5)
