import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403
from s04_heap import build_s04_end  # noqa: E402

SRC = "double *d =\n    (double *) malloc(sizeof(double));"


def man_card():
    lines = VGroup(mono_text("#include <stdlib.h>", 18), mono_text("void *malloc(size_t size);", 18)).arrange(DOWN, aligned_edge=LEFT, buff=0.15)
    head = Text("man malloc", font_size=18, color=DIM)
    body = VGroup(head, lines).arrange(DOWN, aligned_edge=LEFT, buff=0.15)
    box = RoundedRectangle(width=body.width + 0.4, height=body.height + 0.3, corner_radius=0.1).set_fill(CARD_FILL, 1).set_stroke(DIM, 2)
    g = VGroup(box, body.move_to(box)).move_to(CODE_AT)
    g.lines, g.head = lines, head
    return g


def cast_marks(cw):
    ln = cw.line_mob(2)
    # "(double *)" is the first 10 non-space characters of line 2
    chars = [c for c in ln.family_members_with_points()]
    ul = Line(ln.get_left() + DOWN * 0.18, ln.get_left() + DOWN * 0.18 + RIGHT * ln.width * 0.30).set_stroke(CPU_COLOR, 3)
    tag = label("reassurance only", 18, DIM).next_to(cw, DOWN, buff=0.15)
    return ul, tag


def build_s05_end():
    cw = code(SRC, font_size=16)
    ul, tag = cast_marks(cw)
    return cw, ul, tag


class S05Malloc(Ep14Scene):
    def construct(self):
        stu, prof = self.world("surprised", "proud")
        d = self.desk
        old = VGroup(*build_s04_end(d))
        self.own(old)
        self.add(old)
        # S05.1
        with self.narrate("malloc() is simple."):
            self.play(FadeOut(old), run_time=0.5)
            self.play(self.terms.show("malloc()"))
        # S05.2
        self.say("You pass it a size, it either gives you a pointer to the new space, or fails and returns NULL.",
                 prof.change("explaining"))
        # S05.3
        mc = man_card()
        l2 = mc.lines[1]
        u1 = Line(l2.get_left() + DOWN * 0.15 + RIGHT * l2.width * 0.6, l2.get_left() + DOWN * 0.15 + RIGHT * l2.width * 0.85).set_stroke(CPU_COLOR, 3)
        u2 = Line(l2.get_left() + DOWN * 0.15, l2.get_left() + DOWN * 0.15 + RIGHT * l2.width * 0.25).set_stroke(CPU_COLOR, 3)
        self.say("Run man malloc and you'll see the signature: it takes a size_t, and returns a void pointer.",
                 FadeIn(mc), late(2.4, Create(u1)), late(3.6, Create(u2)))
        # S05.4
        self.say("You include stdlib.h. In truth you don't even need to: the C library links in by default. "
                 "The header just lets the compiler check that you call it correctly.",
                 FadeOut(u1), FadeOut(u2), late(0.3, Indicate(mc.lines[0], color=CPU_COLOR, scale_factor=1.05)))
        # S05.5
        cw = code(SRC, font_size=16)
        self.say("Now, nobody types a raw number like ten. That's considered poor form. Instead, we use sizeof().",
                 FadeOut(mc), late(0.5, FadeIn(cw)), late(4.0, self.terms.note("sizeof()")))
        # S05.6
        ln = cw.line_mob(2)
        ring = SurroundingRectangle(VGroup(*ln.family_members_with_points()[-15:]), color=CPU_COLOR, buff=0.05)
        self.say("To make room for a double, malloc(sizeof(double)).", late(1.0, Create(ring)))
        # S05.7
        eight = label("= 8, at compile time", 18, CPU_COLOR).next_to(cw, DOWN, buff=0.15)
        self.say("The compiler turns that into eight at compile time. Which is why sizeof() is an operator, not a function call.",
                 FadeOut(ring), late(0.4, FadeIn(eight, shift=UP * 0.1)))
        # S05.8
        self.say("And what's that (double *) in front of malloc?", FadeOut(eight), stu.change("confused"))
        # S05.9
        ul, tag = cast_marks(cw)
        self.say('A cast. malloc() returns a void pointer: "here is an address, you decide what it means". The cast just tells '
                 'readers, and the compiler, "yes, I know what I\'m doing". It isn\'t needed for correctness.',
                 self.terms.note("cast"), late(0.6, Create(ul)), late(5.0, FadeIn(tag)), prof.change("explaining"))
