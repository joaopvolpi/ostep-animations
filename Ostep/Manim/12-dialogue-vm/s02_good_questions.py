import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403


class S02GoodQuestions(Ep12Scene):
    def construct(self):
        stu, prof = self.world("neutral", "surprised", mode="dialogue")
        boat = sailboat()
        # S02.1
        self.say("Well, professors always say that.", prof.change("explaining"), FadeIn(boat, shift=UP * 0.1))
        # S02.2
        t1 = VGroup(tick_mark(0.3, GREEN_OK, 6), label("good", 24)).arrange(RIGHT, buff=0.12).move_to(P3(0, 1.1))
        t2 = VGroup(tick_mark(0.3, GREEN_OK, 6), label("some thought", 24)).arrange(RIGHT, buff=0.12)
        t2.move_to(P3(0, 0.5)).align_to(t1, LEFT)
        with self.narrate("But what they really mean is: ask questions, if they are good questions, "
                          "and you have actually put a little thought into them."):
            self.play(boat.animate(rate_func=there_and_back).shift(UP * 0.08), run_time=1.6)
            self.play(FadeIn(t1, shift=LEFT * 0.1), run_time=0.6)
            self.wait(2.0)
            self.play(FadeIn(t2, shift=LEFT * 0.1), run_time=0.6)
        # S02.3
        self.say("Well, that sure takes the wind out of my sails.", FadeOut(t1), FadeOut(t2), stu.change("sad"),
                 FadeOut(boat.wind), Transform(boat.sail, limp_sail(boat)),
                 VGroup(boat.hull, boat.mast, boat.sail).animate.shift(DOWN * 0.15))
        # S02.4
        self.say("Mission accomplished.", Succession(prof.change("happy"), FadeOut(VGroup(boat.hull, boat.mast, boat.sail))),
                 min_time=1.5)
        self.beat(0.5)
