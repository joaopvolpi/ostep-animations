import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403

C_SRC = """int array[1000];
for (i = 0; i < 1000; i++)
    array[i] = 0;"""
ASM = [("1024", "movl $0x0,(%edi,%eax,4)"), ("1028", "incl %eax"), ("1032", "cmpl $0x03e8,%eax"), ("1036", "jne  1024")]


def build_asm():
    rows = VGroup()
    for a, ins in ASM:
        rows.add(VGroup(mono_text(a, 18, DIM), mono_text(ins, 18, TEXT)).arrange(RIGHT, buff=0.3))
    rows.arrange(DOWN, buff=0.18, aligned_edge=LEFT).move_to(P3(-6.3, 0.8), aligned_edge=UL)
    return rows


def asm_bar(rows, i):
    return SurroundingRectangle(rows[i], buff=0.06, color=YELLOW, stroke_width=0).set_fill(YELLOW, 0.18)


def asm_loop(rows):
    s = rows[3].get_right() + RIGHT * 0.15
    e = rows[0].get_right() + RIGHT * 0.15
    ar = CurvedArrow(s, e, angle=1.6, tip_length=0.12).set_stroke(DIM, 2)
    ar.tip.set_fill(DIM, 1).set_stroke(DIM)
    return ar


def trace_table():
    return PageTable([(1, 4), (39, 7), (40, 8), (41, 9), (42, 10)], color=CORAL, title="page table @ phys 1 KB").move_to(P3(2.2, 0.5))


def trace_tags(t):
    code = label("code", 16, CPU_COLOR).next_to(t.row_bgs[0], RIGHT, buff=0.15)
    br = Brace(VGroup(*[t.row_bgs[i] for i in range(1, 5)]), RIGHT, buff=0.08).set_color(CORAL)
    arr = label("array", 16, CORAL).next_to(br, RIGHT, buff=0.08)
    return VGroup(code, br, arr)


def facts():
    return label("64 KB address space · 1 KB pages", 18, DIM).move_to(P3(2.2, -1.2))


def s13_end():
    rows = build_asm()
    bar = asm_bar(rows, 3)
    loop = asm_loop(rows)
    t = trace_table()
    return rows, bar, loop, t, trace_tags(t), facts()


class S13TraceSetup(Ep18Scene):
    def construct(self):
        stu, prof = self.world("frustrated", "worried")
        csrc = CodeWalker(C_SRC, font_size=18).move_to(P3(-6.3, 2.3), aligned_edge=UL)
        self.solid(csrc)
        # S13.1
        self.say("To feel the cost, let's watch a real program. A loop that sets every element of a thousand-integer array to zero.",
                 prof.change("explaining"), late(1.0, FadeIn(csrc, shift=DOWN * 0.1)))
        # S13.2
        rows = build_asm()
        self.solid(rows)
        self.say("Compiled, the loop is four instructions at virtual addresses 1024 to 1036:",
                 late(0.8, LaggedStart(*[FadeIn(r[0]) for r in rows], lag_ratio=0.2, run_time=0.8)),
                 late(1.6, LaggedStart(*[FadeIn(r[1]) for r in rows], lag_ratio=0.2, run_time=0.8)))
        # S13.3
        bars = [asm_bar(rows, i) for i in range(4)]
        loop = asm_loop(rows)
        with self.narrate("a move that stores a zero into the array, an increment of the index, a compare with a thousand, and a jump back."):
            self.play(FadeIn(bars[0]), run_time=0.3)
            for i in range(1, 4):
                self.wait(0.9)
                self.play(Transform(bars[0], bars[i]), run_time=0.4)
            self.play(Create(loop), run_time=0.7)
        bar = bars[0]
        # S13.4
        t = trace_table()
        self.solid(t)
        for r in range(5):
            for cont in t.texts[r]:
                cont.set_opacity(0)
        fx = facts()
        self.say("The setup: a sixty-four-kilobyte address space, one-kilobyte pages, and a linear page table at physical address "
                 "one kilobyte.", late(0.8, FadeIn(fx)), late(3.6, FadeIn(t)))
        # S13.5
        tags = trace_tags(t)
        self.say("The code sits on virtual page one, which maps to frame four.",
                 *[c.animate.set_opacity(1) for c in t.texts[0]], late(1.0, FadeIn(tags[0])),
                 late(1.6, LaggedStart(*[Indicate(r[0], color=CPU_COLOR) for r in rows], lag_ratio=0.15, run_time=1.0)))
        # S13.6
        with self.narrate("The array is four thousand bytes, from virtual forty thousand to forty-four thousand: pages thirty-nine "
                          "to forty-two, mapped to frames seven, eight, nine and ten."):
            self.play(FadeOut(csrc), run_time=0.5)
            self.wait(2.4)
            for r in range(1, 5):
                self.play(*[c.animate.set_opacity(1) for c in t.texts[r]], run_time=0.5)
                self.wait(0.3)
            self.play(GrowFromCenter(tags[1]), FadeIn(tags[2]), run_time=0.6)
