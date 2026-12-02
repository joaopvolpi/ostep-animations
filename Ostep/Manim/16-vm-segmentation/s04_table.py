import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403


class S04Table(Ep16Scene):
    def construct(self):
        stu, prof = self.world("curious", "proud")
        self.add(self.terms.docked_now("sparse address space"))
        v, p = vseg(), phys()
        self.add(v, p)
        cpu, pr = cpu_a()
        m = mmu()
        t = table(0)
        self.solid(v, p, m, t)
        # S04.1
        self.say("So each segment needs its own pair. What does the MMU need? Just what you'd expect: three base and bounds pairs.",
                 late(0.4, FadeIn(VGroup(cpu, pr, m))), late(2.4, Create(t, run_time=1.2)))
        # S04.2 - S04.4
        lines = ("Code: base thirty-two K, size two K.", "Heap: base thirty-four K, size three K.",
                 "Stack: base twenty-eight K, size two K.")
        for r, (n, ln) in enumerate(zip(("code", "heap", "stack"), lines), start=1):
            src = t.cell(r, "Size").get_right()
            dst = p.region(n).get_left() + LEFT * 0.05
            link = DashedLine(src, dst, dash_length=0.08).set_stroke(seg_shade(n), 3)
            link.set_stroke(interpolate_color(ManimColor(MEM_COLOR), ManimColor(WHITE), 0.3))
            self.mover(link)
            with self.narrate(ln):
                self.play(t.fill_row(r, VALS_A[r - 1]), run_time=0.8)
                self.play(Create(link), run_time=0.5)
                self.play(Indicate(p.region(n), color=CPU_COLOR, scale_factor=1.05), run_time=0.5)
                self.play(FadeOut(link), run_time=0.3)
        # S04.5
        eq = label("= bounds", 16, DIM).next_to(t.cell(len(t.rows), "Size"), DOWN, buff=0.12)
        self.say("The size is exactly the bounds register from last time. It tells the hardware how many bytes of this segment are valid.",
                 prof.change("explaining"), late(1.2, Indicate(t.value(0, "Size"), color=CPU_COLOR, scale_factor=1.3)),
                 late(1.8, FadeIn(eq, shift=UP * 0.1)))
        # S04.6
        self.beat(0.5)
        self.play(FadeOut(eq), run_time=0.3)
