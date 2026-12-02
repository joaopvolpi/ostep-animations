import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403
from s03_stack import build_s03_end  # noqa: E402

SRC = "void func() {\n    int *x = malloc(sizeof(int));\n}"


def build_s04_end(desk):
    cw = code(SRC)
    bar = cw.add_bar(CPU_COLOR, line=2)
    x = box_at(desk, 0, "x", CORAL)
    blk = heap_block(desk.heap, 0, 1, CORAL)
    ar = arrow(x, blk)
    return cw, bar, x, blk, ar


class S04Heap(Ep14Scene):
    def construct(self):
        stu, prof = self.world("curious", "explaining")
        d = self.desk
        cw0, bar0 = build_s03_end()
        self.add(cw0, bar0)
        # S04.1
        with self.narrate("For long-lived memory, there's the second kind. The heap."):
            self.play(FadeOut(cw0), FadeOut(bar0), run_time=0.5)
            self.play(self.terms.show("heap"))
        # S04.2
        self.say("Here, every allocation and every deallocation is handled explicitly, by you, the programmer.",
                 late(1.5, Indicate(d.heap, color=MEM_COLOR, scale_factor=1.0)))
        # S04.3
        cw, bar, x, blk, ar = build_s04_end(d)
        self.own(x, blk, ar)
        self.say("That's a heavy responsibility. And, as the book says, certainly the cause of many bugs. But if you're careful, "
                 "you can use it without too much trouble. Here's how you put an integer on the heap.", late(6.0, FadeIn(cw)))
        # S04.4
        self.say("int *x = malloc(sizeof(int)).", FadeIn(bar), min_time=2.2)
        # S04.5
        self.say("Look at what lives where. The declaration int *x is a pointer, and the compiler makes room for that on the stack.",
                 late(3.0, GrowFromCenter(x)))
        # S04.6
        self.say("The call to malloc() asks for space for an integer on the heap, and returns its address.",
                 late(1.5, FadeIn(blk, scale=0.6)), late(2.6, GrowArrow(ar)))
        # S04.7
        null = mono_text("NULL", 18, DIM).next_to(x, RIGHT, buff=0.15)
        self.own(null)
        self.say("Upon success. On failure, it returns NULL.",
                 late(1.0, Succession(FadeIn(null, run_time=0.3), Wait(0.6), FadeOut(null, run_time=0.3))))
        # S04.8
        self.say("That address is then stored in the pointer, on the stack.", late(1.0, Indicate(ar, color=TEXT, scale_factor=1.0)))
        # S04.9
        self.say("So one line, two kinds of memory. The pointer lives on the stack, and the integer lives on the heap?",
                 stu.change("surprised"))
        # S04.10
        self.say("Exactly. And because of its explicit nature, the heap is the focus of the rest of this episode.",
                 prof.change("proud"))
