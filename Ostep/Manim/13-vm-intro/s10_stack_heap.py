import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403


class S10StackHeap(Ep13Scene):
    def construct(self):
        stu, prof = self.world("curious", "explaining")
        asp, p, br = build_s09_end()
        self.add(asp, p, br)
        self.solid(asp)
        cw = code10()
        # S10.1
        self.say("You said two more things.", FadeOut(p), FadeOut(br), asp.animate.move_to(P3(-1.6, 0.1)),
                 late(0.5, FadeIn(cw)), min_time=1.6)
        # S10.2
        self.say("The stack keeps track of where the program is in the function call chain.",
                 self.terms.note("stack"), late(0.8, reveal_region(asp, 3)), late(1.2, asp.addresses[3].animate.set_opacity(1)))
        # S10.3
        bar = cw.add_bar(CPU_COLOR, line=2)
        x = var_box("x").move_to(cw.line_point(2, "right") + LEFT * 1.0)
        self.say("It holds local variables, arguments, and return values, and it grows and shrinks as functions call and return.",
                 FadeIn(bar), late(1.0, FadeIn(x)), late(1.6, x.animate(run_time=1.0, path_arc=0.5).move_to(x_spot(asp))))
        # S10.4
        self.say("The heap is for dynamically allocated memory: what you get from malloc() in C, or new in C++ or Java.",
                 self.terms.note("heap"), cw.move_bar(0, 3), late(0.8, reveal_region(asp, 1)),
                 late(1.2, asp.addresses[2].animate.set_opacity(1)), late(2.0, reveal_free(asp)))
        # S10.5
        pb = var_box("p").move_to(cw.line_point(3, "right") + LEFT * 1.0)
        self.say("The program asks for it, the program is responsible for it.",
                 FadeIn(pb), late(0.5, pb.animate(run_time=1.0, path_arc=-0.5).move_to(p_spot(asp))))
