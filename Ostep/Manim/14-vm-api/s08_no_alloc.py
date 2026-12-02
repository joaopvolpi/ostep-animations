import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403

SRC_BAD = 'char *src = "hello";\nchar *dst;\nstrcpy(dst, src);'
SRC_FIX = 'char *src = "hello";\nchar *dst = malloc(strlen(src) + 1);\nstrcpy(dst, src);'


def build_s08_end(desk):
    ch = chip(1, "forgot to allocate")
    cw = code(SRC_FIX, font_size=16)
    bar = cw.add_bar(CPU_COLOR, line=3)
    dst = box_at(desk, 0, "dst", CORAL)
    blk = heap_block(desk.heap, 0, 6, CORAL, HELLO0)
    ar = arrow(dst, blk)
    tk = tick_mark(0.25, GREEN_OK, 5).next_to(blk, RIGHT, buff=0.15)
    return ch, cw, bar, dst, blk, ar, tk


class S08NoAlloc(Ep14Scene):
    def construct(self):
        stu, prof = self.world("curious", "thinking")
        d = self.desk
        # S08.1
        self.say("Now we get to the part you'll get to know well: what goes wrong. Memory errors compile and run with hardly a peep "
                 "from the compiler.", prof.change("worried"))
        # S08.2
        self.say("Compiling is necessary to build a C program. It is far from sufficient.", stu.change("neutral"))
        # S08.3
        ch = chip(1, "forgot to allocate")
        self.say("The first mistake: forgetting to allocate.", FadeIn(ch, shift=LEFT * 0.2))
        # S08.4
        cw = code(SRC_BAD, font_size=16)
        self.say("Many routines expect memory to exist before you call them. strcpy(dst, src) copies a string to a destination pointer.",
                 FadeIn(cw))
        # S08.5
        bar = cw.add_bar(CPU_COLOR, line=2)
        dst = box_at(d, 0, "dst", CORAL)
        void = P3(-0.6, 0.2)
        wild = DashedLine(dst.get_top() + UP * 0.03, void, dash_length=0.1).set_stroke(RED, 4)
        wild.add_tip(tip_length=0.16)
        wild.set_color(RED)
        q = Text("?", font_size=36, color=RED, weight=BOLD).next_to(void, RIGHT, buff=0.12)
        self.own(dst, wild, q)
        self.say('Here, src is "hello", and dst is declared as a char pointer, and... nothing else.',
                 FadeIn(bar), late(1.0, GrowFromCenter(dst)), late(2.5, Create(wild)), late(3.2, FadeIn(q)))
        # S08.6
        term = small_term()
        letters = VGroup(*[mono_text(c, 20, CORAL) for c in "hello"]).arrange(RIGHT, buff=0.05).move_to(dst.get_top() + UP * 0.3)
        self.own(letters)
        with self.narrate("Where does dst point? Nowhere you own. The copy writes into the void, and the program dies with a "
                          "segmentation fault."):
            self.play(cw.move_bar(0, 3), run_time=0.5)
            self.wait(1.2)
            self.play(FadeIn(letters), run_time=0.3)
            self.play(letters.animate.move_to(void).scale(0.3).set_opacity(0), run_time=1.0)
            self.remove(letters)
            self.play(FadeIn(term), run_time=0.4)
            self.play(term.print("Segmentation fault", color=RED), self.terms.note("segmentation fault"), run_time=0.8)
        # S08.7
        self.say("Which the book translates, loosely, as: you did something wrong with memory and I am angry.",
                 Wiggle(term, scale_value=1.03), stu.change("sad"))
        # S08.8
        ch2, cw2, bar2, dst2, blk, ar, tk = build_s08_end(d)
        self.own(blk, ar, tk)
        with self.narrate("The fix: allocate first. malloc(strlen(src) + 1), then copy. Or use strdup() and let the library do both."):
            self.play(FadeOut(VGroup(wild, q, term)), run_time=0.5)
            self.play(Transform(cw, cw2), Transform(bar, bar2), run_time=0.8)
            self.play(FadeIn(VGroup(*blk.squares), shift=RIGHT * 0.2), GrowArrow(ar), run_time=0.8)
            self.play(LaggedStart(*[FadeIn(t, scale=0.6) for t in blk.texts], lag_ratio=0.2), run_time=1.2)
            self.add(blk)
            self.play(GrowFromCenter(tk), run_time=0.4)
        # S08.9
        self.say("And remember our student: it compiled, or it ran once, does not mean it is correct.", prof.change("worried"))
