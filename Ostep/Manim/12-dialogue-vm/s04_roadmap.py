import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403


def scribble():
    f = ParametricFunction(lambda t: P3(0.35 * np.sin(3 * t) + 0.12 * np.cos(7 * t), 0.22 * np.sin(5 * t + 1)),
                           t_range=(0, TAU), color=TEXT).set_stroke(TEXT, 2)
    return f


class S04Roadmap(Ep12Scene):
    def construct(self):
        stu, prof = self.world("surprised", "explaining", mode="dialogue")
        cl, mon = build_s03_end(stu)
        self.add(cl.inner, cl.frame, cl.door, mon)
        col = mon.mem
        self.allow_overlap(mon, cl.inner, "inside the closet")
        self.allow_overlap(cl.door, cl.inner, "door edge")
        # S04.1
        tgt = col.copy().scale(COLUMN_SCALE).move_to(COLUMN_WAIT)
        self.say("That sounds cool. Why is it so hard?", *host_mode_anims(stu, prof, "corner", run_time=0.8),
                 late(0.8, stu.change("excited")), FadeOut(cl.inner), FadeOut(cl.frame), FadeOut(cl.door),
                 col.animate(run_time=1.0).scale(COLUMN_SCALE).move_to(COLUMN_WAIT), FadeOut(mon.eyes))
        # S04.2
        self.say("There are a lot of details, and you have to keep them straight in your head.",
                 prof.change("explaining"), stu.thinks(scribble()))
        # S04.3
        steps, labels = staircase()
        self.say("So we start simple, with a technique called base and bounds,",
                 Succession(AnimationGroup(stu.remove_bubble(), GrowFromEdge(steps[0], DOWN), run_time=0.6),
                            AnimationGroup(Write(labels[0]), hop_to(col, column_on_step(col, 0), anchor="center", squash=0, run_time=0.6),
                                           stu.change("curious"))))
        # S04.4
        self.say("and slowly add complexity.",
                 AnimationGroup(*[GrowFromEdge(s, DOWN) for s in steps[1:]], lag_ratio=0.4, run_time=1.4))
        # S04.5
        self.say("Later come TLBs and multi-level page tables.", Write(labels[1]), Write(labels[2]))
        # S04.6
        self.say("We're only naming them for now.", VGroup(steps[1], steps[2], labels[1], labels[2]).animate.set_opacity(0.4).build())
        # S04.7
        self.say("Eventually, we'll describe a fully functional, modern virtual memory manager.",
                 Succession(Write(labels[3], run_time=0.6),
                            *[hop_to(col, column_on_step(col, i), anchor="center", squash=0, run_time=0.5) for i in (1, 2, 3)]))
        # S04.8
        self.say("Neat!", Succession(stu.change("excited"), ShiftBy(stu, UP * 0.1, run_time=0.2),
                                     ShiftBy(stu, DOWN * 0.1, run_time=0.2)), min_time=1.0)
        self.beat(0.5)
