import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403


class S03Segments(Ep16Scene):
    def construct(self):
        stu, prof = self.world("curious", "thinking")
        v = vseg()
        p = phys(filled=False)
        self.solid(v, p)
        # S03.1
        self.say("Couldn't we just... not store the middle?", FadeIn(v, run_time=0.8))
        # S03.2
        with self.narrate("That's the whole idea, and it's an old one, from the early nineteen-sixties. It's called segmentation."):
            self.play(prof.change("happy"), run_time=0.6)
            self.wait(3.0)
            self.play(self.terms.show("segmentation"))
        # S03.3
        segs = ("code", "heap", "stack")
        addr_for = {"code": (0, 2), "heap": (4, 7), "stack": (14, 16)}
        with self.narrate("Here's our address space again: code from zero to two kilobytes, the heap from four to seven, "
                          "the stack near the top end, from fourteen to sixteen."):
            self.wait(1.4)
            for k, n in enumerate(segs):
                a0, a1 = addr_for[n]
                self.play(Indicate(v.segment(n), color=CPU_COLOR, scale_factor=1.06),
                          Indicate(VGroup(v.addr[a0], v.addr[a1]), color=CPU_COLOR, scale_factor=1.15), run_time=0.9)
                self.wait(0.6)
        # S03.4
        braces = VGroup(*[Brace(v.region(n), RIGHT, buff=0.08).set_color(DIM) for n in segs])
        self.say("Three logically different pieces. Each one is a segment: just a contiguous portion of the address space, "
                 "of a particular length.",
                 LaggedStart(*[GrowFromCenter(b) for b in braces], lag_ratio=0.4, run_time=1.2),
                 late(2.6, self.terms.note("segment")))
        # S03.5
        tags = VGroup(*[label("base/bounds", 13, KERNEL_COLOR).next_to(v.region(n), RIGHT, buff=0.15) for n in segs])
        self.say("Segmentation says: instead of one base and bounds pair in the MMU, give each segment its own pair. "
                 "Now the OS can place each segment anywhere in physical memory, independently.",
                 FadeOut(braces, run_time=0.4), late(2.5, LaggedStart(*[FadeIn(t, shift=LEFT * 0.1) for t in tags],
                                                                    lag_ratio=0.3, run_time=1.2)))
        # S03.6
        with self.narrate("In a physical memory of sixty-four kilobytes, with the OS in the first sixteen, the code goes to "
                          "thirty-two kilobytes, the heap right after it at thirty-four, and the stack at twenty-eight."):
            self.play(FadeIn(p), run_time=0.8)
            self.wait(1.8)
            for n, wait_after in (("code", 0.8), ("heap", 0.9), ("stack", 0.3)):
                cell = v.region(n).copy()
                txt = v.text_of(n).copy()
                tg = tags[segs.index(n)]
                tgt_rect = p.region(n).copy().set_fill(seg_shade(n), 1)
                self.mover(cell, txt)
                self.add(cell, txt)
                self.play(Transform(cell, tgt_rect, path_arc=-0.5), txt.animate(path_arc=-0.5).move_to(tgt_rect),
                          Indicate(tg, color=KERNEL_COLOR, scale_factor=1.1), run_time=1.1)
                self.remove(cell, txt)
                finish_now(p.fill_region(n))
                self.wait(wait_after + 0.4)
        # S03.7
        tick = tick_mark(0.35).next_to(p.region("free", 0), RIGHT, buff=0.12)
        with self.narrate("The empty middle? It goes nowhere. Only used memory gets physical space."):
            self.play(FadeOut(tags), run_time=0.4)
            self.play(Indicate(VGroup(v.cells[1], v.hatches[1], v.cells[3], v.hatches[3], v.brk), color=DIM, scale_factor=1.0), run_time=1.0)
            self.wait(0.6)
            self.play(FadeIn(tick, scale=0.6), run_time=0.4)
            self.wait(0.8)
            self.play(FadeOut(tick), run_time=0.4)
        # S03.8
        with self.narrate("So an address space can be huge and mostly empty, a sparse address space, and it costs only what it uses."):
            self.play(prof.change("proud"), run_time=0.6)
            self.wait(1.6)
            self.play(self.terms.show("sparse address space"))
        self.wait(2.3)
