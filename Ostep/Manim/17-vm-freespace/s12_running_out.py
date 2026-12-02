import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403


class S12RunningOut(Ep17Scene):
    def construct(self):
        stu, prof = self.world("surprised", "explaining")
        row = HeapRow(n=10, cell=0.42, label="heap").place(-3.0, 1.3)
        full = heap_block(row, 0, 10, CORAL)
        self.solid(VGroup(row, full))
        # S12.1
        c = chip("malloc(50)").move_to(P3(2.6, 1.3))
        with self.narrate("One last mechanism. What should the library do when the heap runs out of space?"):
            self.play(stu.change("curious"), FadeIn(row), FadeIn(full), run_time=0.8)
            self.play(FadeIn(c, shift=LEFT * 0.2), run_time=0.5)
            self.play(c.animate.shift(LEFT * 0.35), run_time=0.3)
            self.play(c.animate.shift(RIGHT * 0.35), Indicate(full, color=RED, scale_factor=1.0), run_time=0.4)
        # S12.2
        nul = mono_text("NULL", 24, DIM).next_to(c, DOWN, buff=0.3)
        self.say("The simplest answer is to fail, and return null. In some cases that's the only option.",
                 late(1.4, FadeIn(nul, shift=UP * 0.1)))
        # S12.3
        medal = medal_glyph(0.45).next_to(nul, RIGHT, buff=0.25)
        with self.narrate("And it's an honorable approach. You tried, and though you failed, you fought the good fight."):
            self.play(prof.change("proud"), FadeIn(medal, scale=1.4), run_time=0.7)
            self.wait(3.4)
            self.play(FadeOut(VGroup(c, nul, medal)), run_time=0.5)
        # S12.4
        ukb = UserKernelBoundary(y=0.2, x_range=(-4.6, 4.6), top=0.95, bottom=-1.55, label_x=-4.5, label_size=18)
        tok = KernelToken(scale=0.8).move_to(P3(0, -0.75))
        sb = chip("sbrk", color=KERNEL_COLOR).next_to(row, RIGHT, buff=0.3)
        self.solid(ukb)
        with self.narrate("Most allocators start with a small heap, and ask the OS for more when they run out. On most UNIX "
                          "systems that's a system call like sbrk."):
            self.play(prof.change("explaining"), ukb.draw(run_time=1.2))
            self.play(FadeIn(tok), run_time=0.5)
            self.wait(1.6)
            self.play(FadeIn(sb), run_time=0.4)
            self.play(sb.animate.move_to(P3(1.2, -0.75)), ukb.flash_at(1.6), run_time=0.9)
        # S12.5
        ext = HeapRow(n=4, cell=0.42, label=None).place(row.cell_center(9)[0] + 0.42, 1.3)
        newb = heap_block(ext, 0, 3, MINT)
        self.solid(VGroup(ext, newb, row))
        with self.narrate("The OS finds free physical pages, maps them into the address space of the process, and returns the "
                          "new end of the heap. Now the request can be served."):
            self.play(tok.animate.shift(UP * 0.2), rate_func=there_and_back, run_time=0.5)
            self.play(sb.animate.move_to(P3(row.boundary_x(10) + 0.9, 0.65)), run_time=0.7)
            self.play(FadeOut(sb), Create(ext), run_time=0.7)
            self.wait(1.6)
            self.play(FadeIn(newb, shift=DOWN * 0.2), run_time=0.5)
            self.wait(1.2)
            self.play(FadeOut(VGroup(row, full, ext, newb, ukb, tok)), run_time=0.7)
