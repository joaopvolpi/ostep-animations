import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403

SRC = """// get top 2 bits of 14-bit VA
Seg = (VA & SEG_MASK) >> SEG_SHIFT
// now get offset
Offset = VA & OFFSET_MASK
if (Offset >= Bounds[Seg])
    RaiseException(PROTECTION_FAULT)
else
    PhysAddr = Base[Seg] + Offset
    Register = AccessMemory(PhysAddr)"""


class S08Recipe(Ep16Scene):
    def construct(self):
        stu, prof = self.world("curious", "proud")
        v, p = vseg(), phys()
        t = table(2)
        b = bits_strip("01000001101000")
        self.add(v, p, t, b)
        self.solid(v, p, t, b)
        dx = -2.4
        cw = CodeWalker(SRC, font_size=16)
        cw.move_to(P3(2.5, 0.45))
        if cw.get_right()[0] > 4.8:
            cw.shift(LEFT * (cw.get_right()[0] - 4.8))
        self.solid(cw)
        # S08.1
        with self.narrate("Written as code, here's what the hardware does on every reference."):
            self.play(FadeOut(v), FadeOut(p), run_time=0.5)
            self.play(b.animate.shift(RIGHT * dx), t.animate.shift(RIGHT * dx), run_time=0.8)
            self.play(cw.write_in(run_time=1.4))
        # S08.2
        bar = cw.add_bar(CPU_COLOR, line=2)
        tag = mono_text("SEG_MASK 0x3000 · SEG_SHIFT 12", 14, DIM).next_to(cw, DOWN, buff=0.15)
        tag2 = mono_text("SEG_MASK 0x3000 · SEG_SHIFT 12 · OFFSET_MASK 0xFFF", 14, DIM).move_to(tag)
        self.say("Mask and shift to get the segment number.", FadeIn(bar),
                 late(0.4, Indicate(b.seg_cells, color=VIRT, scale_factor=1.12)), late(1.0, FadeIn(tag)))
        # S08.3
        self.say("Mask to get the offset.", cw.move_bar(0, 4), late(0.4, Indicate(b.off_cells, color=MEM_COLOR, scale_factor=1.05)),
                 late(0.8, Transform(tag, tag2)), min_time=1.8)
        # S08.4
        with self.narrate("If the offset is at least the segment's bounds, raise a protection fault. Otherwise, the physical address "
                          "is the segment's base plus the offset. The offset makes the bounds check easy too."):
            self.play(cw.move_bar(0, 5), run_time=0.5)
            self.play(Indicate(t.value(2, "Size"), color=CPU_COLOR, scale_factor=1.4), run_time=0.8)
            self.play(cw.move_bar(0, 6), run_time=0.5)
            self.wait(1.0)
            self.play(cw.move_bar(0, 8), run_time=0.5)
            self.play(Indicate(t.value(2, "Base"), color=CPU_COLOR, scale_factor=1.4), run_time=0.8)
            self.wait(0.8)
            self.play(cw.move_bar(0, 9), run_time=0.5)
        # S08.5
        qx = [1.1 + 1.0 * i for i in range(4)]
        quads = VGroup(*[Rectangle(width=1.0, height=0.5).move_to(P3(x, 1.0)).set_stroke(MEM_COLOR, 2.5).set_fill(BG, 1)
                         for x in qx])
        qnames = ("00 code", "01 heap", "10", "11 stack")
        qlabels = VGroup(*[label(n, 16).move_to(q) for n, q in zip(qnames, quads)])
        head = label("16KB virtual space", 16, DIM).next_to(quads, UP, buff=0.12)
        self.solid(quads)
        self.say("The top-bits trick has costs.", FadeOut(VGroup(cw, bar, tag), run_time=0.5),
                 late(0.5, FadeIn(VGroup(quads, qlabels, head), run_time=0.6)))
        # S08.6
        unused = label("unused", 14, DIM).next_to(quads[2], DOWN, buff=0.1)
        self.say("With two bits and only three segments, one quarter of the address space, the one-zero segment, goes unused. "
                 "Some systems put code and heap in the same segment and use a single bit.",
                 late(2.0, quads[2].animate.set_fill(DIM, 0.35)), late(2.4, FadeIn(unused, shift=UP * 0.1)))
        # S08.7
        cap = label("max 4 KB", 15, CPU_COLOR).next_to(quads[1], DOWN, buff=0.1)
        q = quads[1]
        fill = Rectangle(width=0.3, height=0.42).set_fill(seg_shade("heap"), 1).set_stroke(width=0)
        fill.move_to(q.get_left() + RIGHT * 0.19)
        wall = Line(q.get_corner(UR), q.get_corner(DR)).set_stroke(RED, 5)
        fill_full = Rectangle(width=0.92, height=0.42).set_fill(seg_shade("heap"), 1).set_stroke(width=0)
        fill_full.move_to(q.get_left() + RIGHT * 0.5)
        self.allow_overlap(fill, qlabels[1], "the heap fill grows under its quadrant label")
        self.allow_overlap(fill, q, "fill inside its quadrant")
        with self.narrate("And each segment is capped: two bits chop sixteen kilobytes into four pieces, so a segment can be at most "
                          "four kilobytes. A heap that wants to grow beyond that is out of luck."):
            self.wait(2.4)
            self.play(FadeIn(cap), run_time=0.5)
            self.bring_to_back(fill)
            self.add(fill)
            self.bring_to_front(qlabels[1])
            self.play(Transform(fill, fill_full), run_time=1.4)
            self.play(Create(wall), run_time=0.3)
            self.play(Indicate(wall, color=RED, scale_factor=1.1), run_time=0.6)
        # S08.8
        lines = VGroup(label("PC → code", 20), label("stack / base pointer → stack", 20), label("anything else → heap", 20))
        for ln, y in zip(lines, (0.6, 0.0, -0.6)):
            ln.move_to(P3(2.6, y))
        with self.narrate("There's also an implicit approach. The hardware looks at how the address was formed. Came from the program "
                          "counter? It's an instruction fetch: code. Based off the stack or base pointer: stack. Anything else: heap."):
            self.play(prof.change("explaining"), FadeOut(VGroup(quads, qlabels, head, unused, cap, fill, wall)), run_time=0.6)
            self.play(self.terms.note("implicit approach"))
            self.wait(2.2)
            for ln, r in zip(lines, (1, 3, 2)):
                self.play(FadeIn(ln, shift=LEFT * 0.1), t.highlight_row(r), run_time=0.5)
                self.wait(1.3)
        # S08.9
        self.beat(0.3)
        v2, p2 = vseg(), phys()
        self.solid(v2, p2)
        self.play(FadeOut(lines), t.unhighlight(), b.clear_bits(), run_time=0.5)
        self.play(b.animate.shift(LEFT * dx), t.animate.shift(LEFT * dx), FadeIn(v2), FadeIn(p2), run_time=0.9)
        # swap in the canonical builders (identical to S09's start) so the cut is pixel-exact
        self.remove(b, t, *b.get_family(), *t.get_family())
        self.add(table(2), bits_strip())
        self.wait(0.2)
