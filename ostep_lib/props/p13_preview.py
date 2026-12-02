"""Preview sheet for the memory-arc props (episodes 12-15).

    python -m manim -ql -s ostep_lib/props/p13_preview.py P13PropSheet
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from manim import *  # noqa: E402,F401
from ostep_lib import *  # noqa: E402,F401


def cap(text, mob, direction=DOWN):
    return Text(text, font_size=16, color=DIM).next_to(mob, direction, buff=0.15)


class P13PropSheet(Scene):
    def construct(self):
        apply_style(self)
        a = address_space_16kb(owner_color=PROCESS_COLORS[0]).move_to([-4.6, 0.2, 0])
        self.add(a, a.region_arrows(), cap("AS16 (owner A, arrows)", a))
        b = address_space_16kb()
        b.move_to([-1.4, 0.2, 0])
        self.add(b)
        finish_now(b.grow_heap(0.6)); finish_now(b.grow_stack(0.4))
        self.add(cap("grow_heap / grow_stack", b))
        c = address_space_16kb(addresses=False, translucent=True, height=3.0, width=1.3).move_to([1.4, 0.6, 0])
        self.add(c, cap("translucent, no addresses", c))
        self._extra()

    def _extra(self):
        names = [n for n in ("physical_512kb",) if n in globals()]
        if names:
            p = physical_512kb().move_to([4.6, 0.2, 0])
            self.add(p, cap("PHYS512", p))
