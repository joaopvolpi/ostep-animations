import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403


class S03Monster(Ep12Scene):
    def construct(self):
        stu, prof = self.world("sad", "happy", mode="dialogue")
        cl = closet(opened=False)
        mon = monster(scale=1.0, opened=False)
        self.allow_overlap(mon, cl.door, "the monster hides behind the closed door")
        self.allow_overlap(mon, cl.inner, "the monster stands inside the closet")
        self.allow_overlap(cl.door, cl.inner, "door over the interior")
        # S03.1: the monster hides behind the closed door
        self.say("In any case, we are not nearly done.", prof.change("explaining"), stu.change("neutral"),
                 FadeIn(VGroup(cl.inner, mon, cl.frame, cl.door)))
        # S03.2
        chip = CPU(size=0.6, label="", pins=3).move_to(P3(-1.8, 2.0))
        tk = tick_mark(0.3, GREEN_OK, 6).move_to(chip.body)
        cpu_g = VGroup(chip, tk)
        self.say("You have just seen how to virtualize the CPU.", FadeIn(cpu_g))
        # S03.3
        hinge = cl.inner.get_left()
        self.say("But there is a big monster waiting in the closet:", FadeOut(cpu_g),
                 cl.door.animate(run_time=1.0).stretch_to_fit_width(0.25).move_to(hinge, LEFT),
                 late(1.0, AnimationGroup(mon.eyes[0].open_lids(), mon.eyes[1].open_lids())),
                 stu.change("surprised"))
        # S03.4
        self.say("memory.", mon.animate(rate_func=lambda t: smooth(t) * (1 + 0.15 * np.sin(PI * t)), run_time=0.8).scale(1.25).build(),
                 min_time=1.0)
        self.play(mon.eyes[0].look_at(stu), mon.eyes[1].look_at(stu))
        self.beat(0.5)
