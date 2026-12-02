import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403


class S03MemoryEasy(Ep13Scene):
    def construct(self):
        stu, prof = self.world("curious", "explaining")
        col, a, arrow, tag = build_s03_end()
        col.cells[0].set_fill(mix(MEM_COLOR, BG, 1 - 0.18), 1)
        col.cells[1].set_fill(mix(MEM_COLOR, BG, 1 - 0.18), 1)
        for t in (*col.texts, *col.addresses):
            t.set_opacity(0)
        a.set_expression("running")
        self.solid(col)
        # S03.1
        self.say("In the early days, memory was simple.", Create(col.cells, run_time=1.2))
        self.add(col)
        # S03.2
        self.say("Physical memory looked like a single column, with address zero at the top.",
                 Succession(col.addresses[0].animate(run_time=0.5).set_opacity(1),
                            Indicate(col.addresses[0], color=CPU_COLOR)))
        # S03.3
        self.say("First comes the operating system: really just a library of routines, sitting at address zero.",
                 col.cells[0].animate.set_fill(KERNEL_COLOR, 0.85), col.texts[0].animate.set_opacity(1))
        # S03.4
        self.say("Above it, one running program, starting at sixty-four kilobytes, and using all the rest.",
                 col.cells[1].animate.set_fill(COL["A"], 0.45), col.texts[1].animate.set_opacity(1),
                 col.addresses[1].animate.set_opacity(1), col.max_label.animate.set_opacity(1))
        # S03.5
        self.say("That's it. No illusions. The program sees the real machine, the real addresses.",
                 FadeIn(a), late(0.6, GrowArrow(arrow)))
        # S03.6
        self.say("Life was easy for OS developers.", prof.change("happy"))
        # S03.7
        self.say("So what changed?", stu.change("curious"), min_time=1.2)
        # S03.8
        self.say("Money. Those machines cost hundreds of thousands, even millions of dollars.",
                 prof.change("explaining"), FadeIn(tag, shift=LEFT * 0.4))
        # S03.9
        self.say("Leaving one idle while a single program waits is a very expensive way to wait.",
                 a.change("blocked"), Wiggle(tag, run_time=1.0))
