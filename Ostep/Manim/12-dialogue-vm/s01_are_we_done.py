import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403


class S01AreWeDone(Ep12Scene):
    def construct(self):
        stu, prof = host_pair("dialogue", "neutral", "neutral")
        self.stu, self.prof = stu, prof
        self.badge = SectionBadge(BADGE_TEXT, accent=VIRT)
        q = question_mark(0.4).next_to(stu, UP, buff=0.15)
        # S01.1
        self.say("So, are we done with virtualization?",
                 Succession(AnimationGroup(FadeIn(stu), FadeIn(prof), Write(self.badge), run_time=0.8),
                            AnimationGroup(stu.change("curious"), GrowFromCenter(q), run_time=0.6)), min_time=2.2)
        # S01.2
        no = Text("NO!", font_size=60, color=VIRT, weight=BOLD).move_to(P3(0, 0.9))
        self.say("No!", prof.change("surprised"), GrowFromCenter(no, rate_func=rush_from), FadeOut(q),
                 Succession(ShiftBy(stu, LEFT * 0.15, run_time=0.2), ShiftBy(stu, RIGHT * 0.15, run_time=0.3)),
                 min_time=1.2)
        # S01.3
        self.say("Hey, no reason to get so excited.", FadeOut(no), stu.change("frustrated"))
        # S01.4
        self.say("I was just asking a question. Students are supposed to do that, right?",
                 Succession(stu.change("neutral"), ShiftBy(stu, UP * 0.1, run_time=0.25), ShiftBy(stu, DOWN * 0.1, run_time=0.25)))
        self.beat(0.5)
