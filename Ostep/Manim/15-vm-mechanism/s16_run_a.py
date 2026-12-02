import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403
from s15_boot import build_s15_end  # noqa: E402


class S16RunA(Ep15Scene):
    def construct(self):
        stu, prof = self.world("curious", "explaining")
        old = VGroup(*build_s15_end())
        self.add(old)
        ch = run_chart()
        rb = readout("", "")
        rb_full = readout()
        # S16.1
        with self.narrate("Now the run, Figure 15.6. To start process A, the OS allocates an entry in the process table, allocates memory for "
                          "the process, sets the base and bounds registers, and executes a return-from-trap into A."):
            self.play(FadeOut(old), run_time=0.6)
            self.play(ch.draw(), FadeIn(rb), run_time=0.8)
            for k in range(4):
                self.play(ch.write_row(*RUN_ROWS_A[k]), run_time=0.6)
                if k == 2:
                    self.play(FadeTransform(rb, rb_full), run_time=0.5)
                self.wait(0.9)
        # S16.2
        with self.narrate("The hardware restores A's registers, moves to user mode, and jumps to A's first instruction."):
            for k in range(4, 7):
                self.play(ch.write_row(*RUN_ROWS_A[k]), run_time=0.6)
                self.wait(0.4)
        # S16.3
        with self.narrate("A runs. To fetch each instruction, the hardware translates the virtual address and fetches. For an explicit load or "
                          "store, it checks that the address is legal, translates, and performs it. The OS isn't involved at all."):
            for k in range(7, 10):
                self.play(ch.write_row(*RUN_ROWS_A[k]), run_time=0.6)
                self.wait(1.4)
