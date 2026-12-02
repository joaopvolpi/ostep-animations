import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403


def scribble_in(rect):
    c = rect.get_center()
    w, h = rect.width * 0.32, rect.height * 0.28
    pts = [c + P3(-w + 2 * w * i / 7, h if i % 2 else -h) for i in range(8)]
    return VMobject().set_points_as_corners(pts).set_stroke(RED, 4)


class S08Protection(Ep13Scene):
    def construct(self):
        stu, prof = self.world("neutral", "thinking")
        ph = phys7()
        cpu, q, a, b, c = build_s07_stage()
        side = VGroup(cpu, q, a, b, c)
        self.add(ph, side)
        self.solid(ph)
        sb, sa, so = ph.slice_of("B"), ph.slice_of("A"), ph.slice_of("OS")
        x = sb.get_right()[0]
        reach = CurvedArrow(P3(x + 0.05, sb.get_y()), P3(x + 0.05, sa.get_y()), angle=-1.6, tip_length=0.18)
        reach.set_stroke(COL["B"], 5)
        reach.tip.set_fill(COL["B"], 1).set_stroke(COL["B"])
        scr = scribble_in(sa)
        self.allow_overlap(scr, ph, "the scribble is drawn on A's slice")
        # S08.1
        self.say("Wait. If we all live in one memory, what stops B from just reaching over and scribbling on A?",
                 stu.change("confused"), side.animate.set_opacity(0.3), late(1.5, Create(reach, run_time=1.0)),
                 late(2.6, Create(scr, run_time=0.8)))
        # S08.2
        self.say("Nothing. Yet.", prof.change("worried"), min_time=1.4)
        # S08.3
        locks, os_lock = slice_locks(ph)
        self.say("That's called a protection problem.", self.terms.note("protection"), FadeOut(reach), FadeOut(scr),
                 late(0.4, AnimationGroup(*[FadeIn(l, shift=LEFT * 0.2) for l in locks], lag_ratio=0.2)))
        # S08.4
        sc = ph.slice_of("C")
        bounce = Arrow(P3(x + 0.1, sc.get_y()), P3(x + 0.1, so.get_y() - 0.1), buff=0, stroke_width=5, tip_length=0.16)
        bounce.set_color(COL["C"]).shift(RIGHT * 0.55)
        with self.narrate("You do not want a process to read another's memory, or worse, write to it. "
                          "Or to touch the OS's own memory."):
            self.wait(2.5)
            self.play(FadeIn(os_lock, shift=LEFT * 0.2), run_time=0.5)
            self.play(GrowArrow(bounce), run_time=0.6)
            self.play(FadeOut(bounce, shift=DOWN * 0.3), os_lock.shake(), run_time=0.6)
