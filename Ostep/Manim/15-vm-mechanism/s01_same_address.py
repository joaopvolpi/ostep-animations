import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403


def small_as(color, at):
    a = address_space_16kb(owner_color=color, addresses=False).scale(0.45).move_to(at)
    t = mono_text("15KB", 14, DIM).next_to(a.stack, LEFT, buff=0.12)
    return a, t


class S01SameAddress(Ep15Scene):
    def construct(self):
        stu, prof = host_pair("dialogue", "neutral", "neutral")
        self.stu, self.prof = stu, prof
        badge = SectionBadge(BADGE_TEXT, accent=VIRT)
        # S01.1
        self.say("Last time you told me every address my program prints is a virtual one, and that every program thinks its "
                 "memory starts at zero.", Write(badge), FadeIn(stu), FadeIn(prof), late(0.8, stu.change("curious")))
        # S01.2
        a, ta = small_as(CORAL, P3(-4.9, 1.2))
        b, tb = small_as(MINT, P3(-3.3, 1.2))
        mem = Memory(cells=6, width=1.0, height=2.6, addresses=False).move_to(P3(4.6, 1.0))
        self.solid(a, b, mem)
        self.say("Right. Program A keeps a variable at fifteen kilobytes. Program B keeps its own variable at fifteen kilobytes too.",
                 prof.change("explaining"), late(1.0, FadeIn(VGroup(a, ta))), late(3.5, FadeIn(VGroup(b, tb))),
                 late(1.0, FadeIn(mem)))
        # S01.3
        tgt = mem.cells[4]
        arA = CurvedArrow(a.stack.get_top() + UP * 0.05, tgt.get_left() + LEFT * 0.05 + UP * 0.05, angle=-0.6, tip_length=0.15)
        arB = CurvedArrow(b.stack.get_top() + UP * 0.05, tgt.get_left() + LEFT * 0.05 + DOWN * 0.05, angle=-0.4, tip_length=0.15)
        for ar, c in ((arA, CORAL), (arB, MINT)):
            ar.set_stroke(c, 3)
            ar.tip.set_fill(c, 1).set_stroke(c)
        self.say("The same address. And neither one overwrites the other?", stu.change("confused"),
                 Create(arA), late(0.5, Create(arB)), late(1.6, Indicate(tgt, color=RED, scale_factor=1.0)))
        # S01.4
        self.say("Neither. And there is only one RAM.", prof.change("happy"), Circumscribe(mem.cells, color=MEM_COLOR, buff=0.08))
        # S01.5
        q = question_mark(0.5).move_to(P3(2.6, 2.0))
        self.say("So somebody is lying.", stu.change("surprised"), late(0.3, GrowFromCenter(q)), min_time=1.6)
        # S01.6
        self.say("Somebody is. The illusion is beautiful, and today we build it. And not slowly: it has to happen on every "
                 "instruction fetch, every load, every store.", late(3.0, FadeOut(VGroup(a, ta, b, tb, mem, arA, arB, q))))
