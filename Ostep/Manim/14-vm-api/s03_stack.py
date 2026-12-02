import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403

SRC = "void func() {\n    int x;\n}"


def build_s03_end():
    cw = code(SRC)
    bar = cw.add_bar(CPU_COLOR, line=3)
    return cw, bar


class S03Stack(Ep14Scene):
    def construct(self):
        stu, prof = self.world("curious", "explaining")
        d = self.desk
        # S03.1
        self.say("C programs use two kinds of memory. The first is the stack.",
                 late(1.5, Indicate(d.stack, color=MEM_COLOR, scale_factor=1.0)),
                 late(1.5, Indicate(VGroup(d.map.stack, d.map.texts[3]), color=MEM_COLOR, scale_factor=1.0)))
        # S03.2
        cw = code(SRC)
        bar = cw.add_bar(CPU_COLOR, line=2)
        self.say("Say a function func() needs an integer, x. You just write int x;. That's it.",
                 FadeIn(cw), late(1.0, FadeIn(bar)))
        # S03.3
        x = box_at(d, 0, "x", CORAL)
        self.own(x)
        self.say("The compiler does the rest. When you call func(), it makes room for x on the stack.",
                 late(2.0, GrowFromCenter(x)))
        # S03.4
        pf = puff(x.get_center())
        self.say("When you return, it takes that room back. You never asked, and you never give back.",
                 cw.move_bar(0, 3), late(1.0, FadeOut(x, scale=0.3)),
                 late(1.0, Succession(FadeIn(pf, scale=0.5, run_time=0.3), FadeOut(pf, scale=1.6, run_time=0.4))))
        # S03.5
        self.say("That's why the book calls it automatic memory: the allocations and deallocations are managed implicitly.",
                 late(1.6, self.terms.note("automatic memory")))
        # S03.6
        self.say("That sounds perfect. Why would I want anything else?", stu.change("curious"))
        # S03.7
        x2 = box_at(d, 0, "x", CORAL)
        self.own(x2)
        self.say('Because of what "takes it back when you return" means. If you want some information to live beyond the call, '
                 "you had better not leave it on the stack.", prof.change("explaining"),
                 late(3.0, Succession(GrowFromCenter(x2, run_time=0.4), Wait(0.8), FadeOut(x2, scale=0.3, run_time=0.4))))
