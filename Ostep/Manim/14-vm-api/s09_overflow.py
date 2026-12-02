import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403
from s08_no_alloc import build_s08_end  # noqa: E402

SRC = "char *dst = malloc(strlen(src));\nstrcpy(dst, src);"
TAG_X = (-2.6, -0.9, 0.55)


def build_s09_stage(desk):
    cw = code(SRC, font_size=16)
    bar = cw.add_bar(CPU_COLOR, line=2)
    dst = box_at(desk, 0, "dst", MINT)
    blk = heap_block(desk.heap, 0, 5, MINT, list("hello"))
    ar = arrow(dst, blk)
    nb = heap_block(desk.heap, 5, 2, GOLD, ["7", "3"])
    return cw, bar, dst, blk, ar, nb


def outcome_tags():
    t1 = label("padding: harmless", 18, DIM).move_to(P3(-1.6, 0.75), aligned_edge=LEFT)
    t2 = label("unused variable", 18, DIM).move_to(P3(-1.6, 0.3), aligned_edge=LEFT)
    t3 = label("live variable!", 18, RED).move_to(P3(-1.6, -0.15), aligned_edge=LEFT)
    lock = Padlock(size=0.3, opened=True).next_to(t3, RIGHT, buff=0.15)
    return t1, t2, t3, lock


def build_s09_end(desk):
    cw, bar, dst, blk, ar, nb = build_s09_stage(desk)
    nb.texts.submobjects[0] = nb._text(NUL, nb.squares[0], RED)
    nb.squares[0].set_fill(RED, 0.35)
    ch = chip(2, "not enough memory")
    return (ch, cw, bar, dst, blk, ar, nb) + tuple(outcome_tags())


class S09Overflow(Ep14Scene):
    def construct(self):
        stu, prof = self.world("sad", "worried")
        d = self.desk
        ch, cw0, bar0, dst0, blk0, ar0, tk0 = build_s08_end(d)
        old = VGroup(cw0, bar0, dst0, blk0, ar0, tk0)
        self.own(old)
        self.add(ch, old)
        # S09.1
        self.say("Close cousin: allocating almost enough. Remember the plus one?", FadeOut(old),
                 late(0.5, ch.swap_to(2, "not enough memory")))
        # S09.2
        cw, bar, dst, blk, ar, nb = build_s09_stage(d)
        empty = heap_block(d.heap, 0, 5, MINT)
        self.own(dst, blk, ar, nb, empty)
        self.say("Leave it out, and dst is one byte too small.", FadeIn(cw), FadeIn(dst), FadeIn(empty), FadeIn(ar), FadeIn(nb))
        # S09.3
        with self.narrate("The copy runs one byte past the end."):
            self.play(FadeIn(bar), run_time=0.3)
            self.remove(empty)
            self.add(blk.squares)
            self.play(LaggedStart(*[FadeIn(t, scale=0.6) for t in blk.texts], lag_ratio=0.2), run_time=1.0)
            self.add(blk)
            self.play(nb.set_text(0, NUL, RED), nb.squares[0].animate.set_fill(RED, 0.35), run_time=0.5)
        # S09.4
        self.say("This is called a buffer overflow.", self.terms.show("buffer overflow"))
        # S09.5
        self.say("And that crashes right away, right?", stu.change("excited"))
        # S09.6
        self.say("Sometimes. That's the nasty part. Depending on how malloc() is implemented, the program often runs seemingly fine.",
                 prof.change("worried"))
        t1, t2, t3, lock = outcome_tags()
        # S09.7
        self.say("The byte might land in the padding the library added.", late(0.8, FadeIn(t1, shift=UP * 0.1)))
        # S09.8
        self.say("Or on a variable nobody uses any more.", late(0.5, FadeIn(t2, shift=UP * 0.1)))
        # S09.9
        self.say("Or on a variable that is in use.", late(0.5, FadeIn(t3, shift=UP * 0.1)),
                 late(1.0, Indicate(VGroup(nb.squares[0], nb.texts[0]), color=RED, scale_factor=1.1)))
        # S09.10
        self.say("In the best cases, an overflow is harmless. In others, it is the root of many security vulnerabilities.",
                 late(3.0, GrowFromCenter(lock)))
        # S09.11
        self.say("And here's the lesson again: even though it ran correctly once, it doesn't mean it's correct.", stu.change("sad"))
