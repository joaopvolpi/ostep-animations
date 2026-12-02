import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403


class S07StayInMemory(Ep13Scene):
    def construct(self):
        stu, prof = self.world("frustrated", "explaining")
        m, cpu6_, b6, clk, d, bubble = build_s06_end(stu)
        self.add(m, cpu6_, b6, clk, d, bubble)
        stu.bubble = bubble
        self.solid(m)
        # S07.1
        self.say("Exactly. Leave the processes in memory and switch between them there.",
                 stu.remove_bubble(), FadeOut(VGroup(m, cpu6_, b6, clk, d)), prof.change("happy"), late(0.5, stu.change("neutral")))
        # S07.2
        ph = phys7(filled=False)
        self.solid(ph)
        self.say("Here's the book's picture of a 512-kilobyte machine.",
                 Create(ph.cells, run_time=1.2), late(0.6, FadeIn(ph.addresses)))
        self.add(ph)
        # S07.3
        self.say("The OS at the top.", ph.fill_slice("OS"), min_time=1.4)
        # S07.4
        self.say("Then three processes, A, B and C, each with a small slice carved out for it.",
                 Succession(ph.fill_slice("C"), ph.fill_slice("B"), ph.fill_slice("A"), ph.show_free()))
        # S07.5
        cpu, q, a, b, c = build_s07_stage()
        self.say("One CPU, so one runs while the other two wait in the ready queue.",
                 FadeIn(cpu), FadeIn(a), FadeIn(q), FadeIn(b), FadeIn(c))
        # S07.6
        with self.narrate("Switching is fast again."):
            q.remove_item(b)
            q.items.append(a)
            self.play(hop_to(b, cpu.slot_point(), squash=0), hop_mover(a, q.slot_point(1)), hop_mover(c, q.slot_point(0)), run_time=0.7)
            q.items = [c, b]
            self.play(hop_mover(b, q.slot_point(1)), hop_to(a, cpu.slot_point(), squash=0), run_time=0.7)
            q.items = [b, c]
            self.play(hop_mover(b, q.slot_point(0)), hop_mover(c, q.slot_point(1)), run_time=0.5)
        # S07.7
        self.say("But now there's a new problem.", prof.change("thinking"), min_time=1.6)
        self.beat(0.5)
