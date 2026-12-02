import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403
from s15_brk_mmap import build_s15_end  # noqa: E402

SRC = "int *a = calloc(3, sizeof(int));\na = realloc(a, 6 * sizeof(int));"


class S16CallocRealloc(Ep14Scene):
    def construct(self):
        stu, prof = self.world("curious", "explaining", stack=False)
        d = self.desk
        old = VGroup(*build_s15_end(d))
        self.own(old)
        self.add(old)
        sp = VGroup(d.stack, d.stack_wedge)
        # S16.1
        cw = code(SRC, font_size=16)
        bar = cw.add_bar(CPU_COLOR, line=1)
        a = box_at(d, 0, "a", CORAL)
        blk = heap_block(d.heap, 0, 3, CORAL, ["0", "0", "0"])
        nb = heap_block(d.heap, 3, 2, GOLD)
        ar = arrow(a, blk)
        self.own(a, blk, nb, ar)
        with self.narrate("A couple more calls, briefly. calloc() allocates and zeroes the memory before it returns, which prevents "
                          "the uninitialized reads we saw earlier."):
            self.play(FadeOut(old), run_time=0.6)
            d.add(d.stack_wedge, d.stack)
            self.play(FadeIn(sp), FadeIn(cw), FadeIn(bar), run_time=0.7)
            self.play(FadeIn(nb), GrowFromCenter(a), run_time=0.5)
            self.play(FadeIn(blk, scale=0.7), GrowArrow(ar), run_time=0.7)
        # S16.2
        big = heap_block(d.heap, 5, 6, CORAL)
        ar2 = arrow(a, big)
        flies = VGroup(*[t.copy() for t in blk.texts])
        self.own(big, ar2, flies)
        with self.narrate("And realloc() is for when your array needs to grow: it makes a new, larger region, copies the old one "
                          "into it, and returns a pointer to the new region."):
            self.play(cw.move_bar(0, 2), run_time=0.4)
            self.wait(0.6)
            self.play(FadeIn(big, scale=0.8), run_time=0.6)
            self.play(*[f.animate.move_to(big.squares[i]) for i, f in enumerate(flies)], run_time=0.9)
            self.play(free_block(blk), ReplacementTransform(ar, ar2), run_time=0.7)
        # S16.3
        self.beat(0.5)
        self.play(FadeOut(VGroup(cw, bar, a, ar2, big, flies, nb)), run_time=0.6)
