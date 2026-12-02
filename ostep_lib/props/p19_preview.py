"""Preview sheet for the episode-19 TLB props.

    python -m manim -ql -s ostep_lib/props/p19_preview.py P19PropSheet
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from manim import *  # noqa: E402,F401
from ostep_lib import *  # noqa: E402,F401


class P19PropSheet(Scene):
    def construct(self):
        apply_style(self)
        t = TLBTable(4)
        t.set_row_now(0, ["6", "3"])
        t.set_row_now(1, ["7", "6"])
        self.add(TLBBox(t).move_to([-3.5, 1.6, 0]))
        t2 = TLBTable(4, ("VPN", "PFN", "valid", "prot", "ASID"), col_widths=(0.8, 0.9, 0.8, 0.8, 0.8))
        t2.set_row_now(0, ["10", "100", "1", "rwx", "1"], tint=PROCESS_COLORS[0])
        t2.set_row_now(2, ["10", "170", "1", "rwx", "2"], tint=PROCESS_COLORS[1])
        self.add(t2.move_to([3, 1.6, 0]))
        s = HitMissStrip(10, label="walk").move_to([-3, -0.5, 0])
        s.stamp_all([0, 1, 1, 0, 1, 1, 1, 0, 1, 1])
        self.add(s, TripCounter(2).move_to([2.5, -0.5, 0]), exception_flag().move_to([5.2, -0.5, 0]))
        self.add(MipsEntry().move_to([0, -2.3, 0]))
