import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403
from s13_trace_setup import s13_end  # noqa: E402

PT_COL = "#BDBDBD"


class S14TraceRun(Ep18Scene):
    def counter(self, n):
        return mono_text(str(n), 22, YELLOW)

    def construct(self):
        stu, prof = self.world("frustrated", "explaining")
        rows, bar, loop, t, tags, fx = s13_end()
        self.solid(rows, t)
        self.add(rows, bar, loop, t, tags, fx)
        plot = MemoryTracePlot()
        self.solid(plot)
        cl = label("this iteration:", 20, TEXT)
        cn = self.counter(0)
        c10 = mono_text("/ 10", 22, TEXT)
        cnt = VGroup(cl, cn, c10).arrange(RIGHT, buff=0.15, aligned_edge=DOWN).move_to(P3(0, -2.05))
        acc = MemoryTracePlot.book_iteration(0)

        def bump(n):
            return Transform(cn, self.counter(n).move_to(cn, aligned_edge=DOWN))

        # S14.1
        with self.narrate("Now run it. Each instruction fetch makes two references:"):
            self.play(FadeOut(VGroup(rows, bar, loop, t, tags, fx)), run_time=0.6)
            self.play(FadeIn(plot), FadeIn(cnt), run_time=0.8)
        # S14.2
        with self.narrate("one to the page table to find the code's frame, then one for the instruction itself."):
            self.play(plot.tick(acc[0][0], 0, acc[0][1]), bump(1), run_time=0.5)
            self.wait(1.4)
            self.play(plot.tick(acc[1][0], 1, acc[1][1], label="mov"), bump(2), run_time=0.5)
        # S14.3
        with self.narrate("The move adds two more: a page-table access to translate the array address, then the store into the array."):
            self.wait(1.0)
            self.play(plot.tick(acc[2][0], 2, acc[2][1]), bump(3), run_time=0.5)
            self.wait(1.6)
            self.play(plot.tick(acc[3][0], 3, acc[3][1]), bump(4), run_time=0.5)
        # S14.4
        with self.narrate("So one trip through the loop is…"):
            self.play(stu.change("surprised"), run_time=0.4)
            for j in range(4, 10):
                self.play(plot.tick(acc[j][0], j, acc[j][1]), bump(j + 1), run_time=0.25)
        # S14.5
        code_t = plot.ticks_in("code", range(10))
        arr_t = plot.ticks_in("array", range(10))
        pt_t = plot.ticks_in("page table", range(10))
        with self.narrate("Ten memory accesses. Four instruction fetches, one store into the array, and five page-table lookups."):
            self.play(prof.change("explaining"), run_time=0.4)
            self.wait(1.0)
            self.play(LaggedStart(*[Indicate(b, color=CPU_COLOR, scale_factor=1.8) for b in code_t], lag_ratio=0.2), run_time=1.0)
            self.play(*[Indicate(b, color=CORAL, scale_factor=1.8) for b in arr_t], run_time=0.8)
            self.play(LaggedStart(*[Indicate(b, color=WHITE, scale_factor=1.8) for b in pt_t], lag_ratio=0.2), run_time=1.0)
        # S14.6
        five = mono_text("5 / 10", 16, KERNEL_COLOR).next_to(plot.names[0], DOWN, buff=0.12)
        self.say("Half the traffic is just translating.", *[b.animate.set_fill(KERNEL_COLOR, 1) for b in pt_t], FadeIn(five),
                 min_time=2.0)
        # S14.7
        with self.narrate("Plotted over five iterations, a pattern appears: the code addresses repeat, the array creeps upward, "
                          "and underneath, the page table is hit again and again."):
            self.play(self.terms.note("memory trace"), run_time=0.8)
            for i in range(1, 5):
                self.play(plot.run_iteration(i, run_time=0.8))
        # S14.8
        with self.narrate("And this is only a few lines of C. It definitely gets worse from here. The book says sorry. "
                          "It isn't really sorry."):
            self.play(prof.change("happy"), run_time=0.5)
            self.wait(5.0)
            self.play(FadeOut(plot), FadeOut(cnt), FadeOut(five), run_time=0.6)
