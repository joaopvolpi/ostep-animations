import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403

RECAP = ["1. Linear table: 4 MB, mostly invalid", "2. Bigger pages → internal fragmentation",
         "3. Hybrid: a page table per segment", "4. Multi-level: directory + pages of PTEs",
         "5. Trade-off: +1 load per TLB miss"]
RECAP_SAY = ["A linear page table costs four megabytes per process, mostly spent on invalid entries.",
             "Bigger pages shrink it, but bring back internal fragmentation.",
             "The hybrid gives each segment its own page table, but keeps segmentation's rigidity and external fragmentation.",
             "A multi-level page table chops the table into pages and doesn't allocate the empty ones; a page directory tracks the rest.",
             "It's a time-space trade-off: smaller tables, but an extra memory load on every TLB miss."]
YS = (1.3, 0.55, -0.2, -0.95, -1.7)


def recap_group():
    head = label("Today", 34, TEXT).move_to(P3(0, 2.1))
    icons = [mini_linear(0.55), mini_bigpage(0.5), mini_segments(0.55), mini_tree(0.5), mini_seesaw(0.6)]
    rows = []
    for t, ic, y in zip(RECAP, icons, YS):
        ic.move_to(P3(-4.2, y))
        tx = label(t, 24, TEXT).move_to(P3(-3.6, y), aligned_edge=LEFT)
        rows.append(VGroup(ic, tx))
    return head, rows


class S22Recap(Ep20Scene):
    def construct(self):
        stu, prof = self.world("excited", "explaining", strip=False)
        head, rows = recap_group()
        self.say("So, today:", stu.change("neutral"), prof.change("neutral"), Write(head), min_time=1.4)
        for r, s in zip(rows, RECAP_SAY):
            self.say(s, FadeIn(r, shift=RIGHT * 0.2, run_time=0.8))
        self.beat(1.5)
