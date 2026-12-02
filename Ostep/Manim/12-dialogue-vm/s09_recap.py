import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403


class S09Recap(Ep12Scene):
    def construct(self):
        stu, prof = self.world("excited", "surprised", mode="corner")
        boxA, boxB, b, tomb, token, w, lock = build_s08_end()
        stage = VGroup(boxA, boxB, b, tomb, token, w, lock)
        self.add(stage)
        head, lines, icons = build_recap()
        # S09.1
        self.say("So, what do we carry into memory?", FadeOut(stage), stu.change("neutral"), prof.change("neutral"),
                 late(0.5, Write(head)))
        texts = ("One: it is the next monster, and we will tame it in small steps.",
                 "Two: every address a program generates is virtual.",
                 "Three: the OS, with hardware help, turns it into a real one.",
                 "And the reasons? Ease of use, and protection.")
        # S09.2 - S09.5
        for t, l, ic in zip(texts, lines, icons):
            self.say(t, Write(l, run_time=1.0), FadeIn(ic, scale=0.8))
        self.beat(1.5)
