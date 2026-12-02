"""Preview sheet for the episode-14 heap helpers.

    python -m manim -ql -s ostep_lib/props/p14_preview.py P14PropSheet
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from manim import *  # noqa: E402,F401
from ostep_lib import *  # noqa: E402,F401


class P14PropSheet(Scene):
    def construct(self):
        apply_style(self)
        heap = HeapRow(12).place(-3.0, 1.5)
        stack = HeapRow(12, label="stack", label_side=DOWN).place(-3.0, -1.0)
        b = heap_block(heap, 0, 6, PROCESS_COLORS[0], list("hello") + [NUL])
        g = heap_block(heap, 7, 2, PROCESS_COLORS[2]).grey().build() if False else heap_block(heap, 7, 2, DIM)
        x = var_box("x", PROCESS_COLORS[0]).move_to(stack.cell_center(0))
        arr = pointer_arrow(x, b.bottom_point(0), PROCESS_COLORS[0])
        y = var_box("y", PROCESS_COLORS[1]).move_to(stack.cell_center(2))
        arr2 = pointer_arrow(y, heap.cell_center(7) + DOWN * 0.21, PROCESS_COLORS[1], dashed=True)
        brk = BreakMarker(heap, 10)
        chip = ErrorChip(5, "dangling pointer").move_to([3.6, 2.1, 0])
        gc = GarbageCollector().move_to([3.6, 0.3, 0])
        self.add(heap, stack, b, g, x, arr, y, arr2, brk, chip, gc)
