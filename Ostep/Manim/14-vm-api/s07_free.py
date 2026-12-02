import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403
from s06_sizeof import build_s06_end  # noqa: E402

SRC = "int *x = malloc(10 * sizeof(int));\n...\nfree(x);"


class S07Free(Ep14Scene):
    def construct(self):
        stu, prof = self.world("surprised", "explaining")
        d = self.desk
        old = VGroup(*build_s06_end(d))
        self.own(old)
        self.add(old)
        # S07.1
        self.say("It turns out that allocating is the easy part. Knowing when, how, and even if to free memory is the hard part.",
                 FadeOut(old), prof.change("explaining"))
        # S07.2
        cw = code(SRC, font_size=16)
        x = box_at(d, 0, "x", CORAL)
        blk = heap_block(d.heap, 0, 10, CORAL)
        ar = arrow(x, blk)
        self.own(x, blk, ar)
        self.say("To release heap memory you no longer use, call free() with the pointer malloc() gave you.",
                 late(1.6, self.terms.note("free()")), FadeIn(cw), late(0.8, GrowFromCenter(x)),
                 late(1.2, FadeIn(blk, shift=RIGHT * 0.2)), late(1.8, GrowArrow(ar)))
        # S07.3
        bar = cw.add_bar(CPU_COLOR, line=3)
        self.say("That's all it takes: one argument.", FadeIn(bar), min_time=1.8)
        # S07.4
        self.say("Wait. How does it know how much to free? I didn't tell it the size.", stu.change("curious"))
        # S07.5
        tag = label("40", 16, CPU_COLOR).next_to(blk.squares[9], DOWN, buff=0.08)
        hdr = VGroup(blk, tag)
        with self.narrate("You didn't. The allocation library keeps track of the size of each region itself. "
                          "All you have to do is hand the pointer back."):
            self.play(prof.change("thinking"), FadeIn(tag, shift=DOWN * 0.1), run_time=0.6)
            self.wait(3.0)
            self.play(free_block(hdr), FadeOut(ar), run_time=0.7)
            self.play(FadeOut(VGroup(x, bar, cw)), run_time=0.6)
