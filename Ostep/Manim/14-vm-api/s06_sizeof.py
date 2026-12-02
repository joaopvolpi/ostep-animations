import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403
from s05_malloc import build_s05_end  # noqa: E402

SRC_P = 'int *x = malloc(10 * sizeof(int));\nprintf("%d\\n", sizeof(x));'
SRC_A = 'int x[10];\nprintf("%d\\n", sizeof(x));'
SRC_S = "char *t = malloc(strlen(s) + 1);"


def build_s06_end(desk):
    cw = code(SRC_S)
    blk = heap_block(desk.heap, 0, 6, GOLD, HELLO0)
    tag = label("+1", 20, CPU_COLOR).next_to(blk.squares[5], UP, buff=0.08)
    return cw, blk, tag


class S06Sizeof(Ep14Scene):
    def construct(self):
        stu, prof = self.world("confused", "explaining")
        d = self.desk
        old = VGroup(*build_s05_end())
        self.add(old)
        # S06.1
        self.say("Careful. sizeof() is not always the number you expect.", FadeOut(old))
        # S06.2
        cw = code(SRC_P, font_size=16)
        x = box_at(d, 0, "x", CORAL)
        blk = heap_block(d.heap, 0, 10, CORAL)
        ar = arrow(x, blk)
        self.own(x, blk, ar)
        self.say("Look at this. We allocate space for an array of ten integers. Fine.", FadeIn(cw),
                 late(1.2, GrowFromCenter(x)), late(1.8, FadeIn(blk, shift=RIGHT * 0.2)), late(2.6, GrowArrow(ar)))
        # S06.3
        bar = cw.add_bar(CPU_COLOR, line=2)
        term = small_term()
        self.say("Then we print sizeof(x).", FadeIn(bar), FadeIn(term), min_time=1.8)
        # S06.4
        self.say("Four. Or eight on a 64-bit machine. Not forty.", term.print("8"))
        # S06.5
        self.say("What? I asked for ten integers!", stu.change("surprised"))
        # S06.6
        br = Brace(x, DOWN, buff=0.05).set_color(CPU_COLOR)
        bt = label("8 bytes", 18, CPU_COLOR).next_to(br, DOWN, buff=0.05)
        self.own(br, bt)
        self.say("But sizeof() doesn't know that. It looks at the type of x. And x is a pointer, and a pointer is four or eight bytes, "
                 "no matter how much it points at. It's the size of the arrow, not of the thing the arrow points to.",
                 prof.change("explaining"), late(3.0, GrowFromCenter(br)), late(3.4, FadeIn(bt)))
        # S06.7
        cw2 = code(SRC_A, font_size=16)
        arr = VGroup(*[Square(0.37).set_fill(CORAL, 0.75).set_stroke(outline_of(CORAL), 2).move_to(d.stack.cell_center(i)) for i in range(10)])
        br2 = Brace(arr, DOWN, buff=0.05).set_color(CPU_COLOR)
        bt2 = label("40 bytes", 18, CPU_COLOR).next_to(br2, DOWN, buff=0.05)
        self.own(arr, br2, bt2)
        with self.narrate("Contrast that with int x[10]. Here the compiler can see that you have ten integers, so sizeof(x) gives forty."):
            self.play(FadeOut(VGroup(br, bt, x, blk, ar, bar, cw)), run_time=0.6)
            self.play(FadeIn(cw2), run_time=0.5)
            self.play(LaggedStart(*[FadeIn(s, scale=0.6) for s in arr], lag_ratio=0.1), run_time=1.2)
            self.play(GrowFromCenter(br2), FadeIn(bt2), run_time=0.6)
            self.play(term.print("40"), run_time=0.4)
        # S06.8
        cw3, sblk, tag = build_s06_end(d)
        self.own(sblk, tag)
        self.say("One more trap: strings. To copy a string, don't use sizeof(). Use malloc(strlen(s) + 1).",
                 FadeOut(VGroup(cw2, arr, br2, bt2, term)), late(0.6, FadeIn(cw3)), late(2.5, FadeIn(sblk, shift=RIGHT * 0.2)))
        # S06.9
        self.say("The plus one is for the end-of-string character. Forget it, and you'll be one byte short. "
                 "Remember that: we'll meet it again.",
                 late(1.0, Indicate(VGroup(sblk.squares[5], sblk.texts[5]), color=CPU_COLOR, scale_factor=1.15)), late(1.2, FadeIn(tag)))
