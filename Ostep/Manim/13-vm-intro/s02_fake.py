import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403


class S02Fake(Ep13Scene):
    def construct(self):
        self.world(hosts=False)
        term, lines, cracks, st = build_s01_end()
        self.add(term, cracks, st)
        self.allow_overlap(cracks, None, "cracks on the numbers")
        self.allow_overlap(st, None, "stamp on the terminal")
        stu, prof = host_pair("corner", "neutral", "neutral")
        self.stu, self.prof = stu, prof
        # S02.1
        self.say("The addresses my program prints are fake?", FadeIn(stu), FadeIn(prof), late(0.5, stu.change("surprised")),
                 min_time=2.2)
        # S02.2
        soft = stamp("ARRANGED", DIM).move_to(st)
        self.allow_overlap(soft, None, "stamp on the terminal")
        self.say('"Fake" is harsh. Remember last time: every address a program generates is virtual. '
                 "Let's say carefully arranged.", prof.change("happy"), late(3.5, Transform(st, soft)))
        # S02.3
        self.say("To see why the OS tells this story, we have to go back to a time when it didn't need to.",
                 FadeOut(VGroup(term, cracks, st)), prof.change("explaining"), stu.change("curious"))
