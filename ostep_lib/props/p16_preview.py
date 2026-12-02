"""Preview of the episode-16 props: python -m manim -ql -s ostep_lib/props/p16_preview.py P16PropSheet"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from manim import *  # noqa: E402
from ostep_lib import *  # noqa: E402
from ostep_lib.props.p16_segments import *  # noqa: E402


class P16PropSheet(Scene):
    def construct(self):
        apply_style(self)
        v = SegAddressSpace(owner_color=PROCESS_COLORS[0]).move_to([-5.0, 0.3, 0])
        p = SegPhys64().move_to([-2.2, 0.3, 0])
        p.add_address(26)
        t = SegmentTable(values=[("32K", "2K"), ("34K", "3K"), ("28K", "2K")], top=(1.6, 2.4))
        bits = SegAddressBits().move_to([1.6, 0.2, 0])
        bits.brackets_now()
        for a in bits.write_groups("01000001101000", [2, 4, 4, 4]):
            pass
        t2 = SegmentTable(values=[("32K", "2K"), ("34K", "3K"), ("28K", "2K")], top=(1.6, -1.2))
        finish_now(t2.add_column("", ["00", "01", "11"], 0.5, at=0))
        finish_now(t2.add_column("Grows +?", ["1", "1", "0"], 1.0))
        finish_now(t2.add_column("Protection", ["Read-Execute", "Read-Write", "Read-Write"], 1.5))
        f = FragColumn([("OS", 0, 8, KERNEL_COLOR), ("A", 16, 32, PROCESS_COLORS[0]), ("B", 40, 48, PROCESS_COLORS[1]),
                        ("C", 56, 64, PROCESS_COLORS[2])]).move_to([5.6, 0.3, 0])
        self.add(v, p, t, bits, t2, f)
