import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403

SRC5 = "free(x);\ny = malloc(16);\n*x = 7;"
SRC6 = "free(x);\nfree(x);"
SRC7 = "int *x = malloc(16);\nfree(x + 2);"


class S13FreeWrong(Ep14Scene):
    def construct(self):
        stu, prof = self.world("confused", "worried")
        d = self.desk
        ch = chip(4, "forgot to free")
        self.add(ch)
        # S13.1
        cw = code(SRC5, font_size=16)
        x = box_at(d, 0, "x", CORAL)
        blk = heap_block(d.heap, 0, 4, CORAL)
        ar = arrow(x, blk)
        dash = arrow(x, blk, dashed=True)
        self.own(x, blk, ar, dash)
        with self.narrate("Fifth: freeing too early. You call free(), and then keep using the pointer."):
            self.play(ch.swap_to(5, "dangling pointer"), FadeIn(VGroup(cw, x, blk, ar)), run_time=0.8)
            bar = cw.add_bar(CPU_COLOR, line=1)
            self.play(FadeIn(bar), run_time=0.4)
            self.wait(0.8)
            self.play(free_block(blk), ReplacementTransform(ar, dash), run_time=0.8)
        # S13.2
        self.say("That's a dangling pointer. It still holds the old address, but the memory is no longer yours.",
                 self.terms.note("dangling pointer"), late(1.2, Indicate(dash, color=CORAL, scale_factor=1.0)))
        # S13.3
        y = box_at(d, 2, "y", MINT)
        blk2 = heap_block(d.heap, 0, 4, MINT)
        ar2 = arrow(y, blk2, i=1)
        seven = mono_text("7", 20, RED).move_to(blk2.squares[0])
        self.own(y, blk2, ar2, seven)
        with self.narrate("The next use might crash. Or, if you call malloc() again, the library may hand that same memory to someone "
                          "else, and now two parts of your program are scribbling on each other."):
            self.wait(2.4)
            self.play(cw.move_bar(0, 2), run_time=0.4)
            self.play(GrowFromCenter(y), FadeIn(blk2), GrowArrow(ar2), run_time=0.8)
            self.wait(1.0)
            self.play(cw.move_bar(0, 3), run_time=0.4)
            self.play(blk2.squares.animate.set_fill(CORAL, 0.75), run_time=0.3)
            self.play(blk2.squares.animate.set_fill(MINT, 0.75), FadeIn(seven, scale=1.5), run_time=0.3)
        case5 = VGroup(cw, bar, x, dash, y, blk2, ar2, seven)
        # S13.4
        cw6 = code(SRC6, font_size=16)
        blk6 = heap_block(d.heap, 0, 4, CORAL)
        x6 = box_at(d, 0, "x", CORAL)
        ar6 = arrow(x6, blk6)
        self.own(blk6, x6, ar6)
        with self.narrate("Sixth: freeing twice. A double free."):
            self.play(FadeOut(case5), ch.swap_to(6, "double free"), run_time=0.6)
            self.play(FadeIn(VGroup(cw6, x6, blk6, ar6)), self.terms.note("double free"), run_time=0.6)
            bar6 = cw6.add_bar(CPU_COLOR, line=1)
            self.play(FadeIn(bar6), run_time=0.3)
            self.play(free_block(blk6), run_time=0.5)
        # S13.5
        a, b = d.heap.cell_center(0), d.heap.cell_center(3)
        crack = VMobject().set_points_as_corners([a + LEFT * 0.15 + (UP if i % 2 else DOWN) * 0.12 + RIGHT * (b[0] - a[0] + 0.3) * i / 6
                                                  for i in range(7)]).set_stroke(RED, 4)
        self.own(crack)
        self.say("The result is undefined. The allocation library may get confused and do all sorts of weird things. "
                 "Crashes are the common outcome.", cw6.move_bar(0, 2), late(0.6, Create(crack)))
        case6 = VGroup(cw6, bar6, x6, ar6, crack)
        # S13.6
        cw7 = code(SRC7, font_size=16)
        blk7 = heap_block(d.heap, 0, 4, CORAL)
        x7 = box_at(d, 0, "x", CORAL)
        ar7 = arrow(x7, blk7)
        bad = pointer_arrow(x7, blk7.bottom_point(2), RED)
        bl = mono_text("x+2", 16, RED).next_to(bad.get_center(), RIGHT, buff=0.1)
        self.own(blk7, x7, ar7, bad, bl)
        self.say("Seventh: calling free() incorrectly. free() expects a pointer that malloc() gave you.",
                 FadeOut(case6), late(0.3, ch.swap_to(7, "invalid free")), late(0.6, FadeIn(VGroup(cw7, x7, blk7, ar7))),
                 late(3.0, GrowArrow(bad)), late(3.2, FadeIn(bl)))
        # S13.7
        bar7 = cw7.add_bar(CPU_COLOR, line=2)
        xm = x_mark(0.3, RED, 6).move_to(blk7.squares[2].get_center() + DOWN * 0.45)
        self.own(xm)
        self.say("Anything else, and bad things happen. That's an invalid free.", FadeIn(bar7), self.terms.note("invalid free"),
                 late(1.0, Create(xm)), late(1.0, Wiggle(bad)))
        # S13.8
        self.say("So that's seven ways to hurt myself with two functions.", stu.change("frustrated"))
        # S13.9
        self.say("Seven ways. And you've heard all of them now.", prof.change("happy"),
                 late(0.8, FadeOut(VGroup(cw7, bar7, x7, blk7, ar7, bad, bl, xm, ch))))
