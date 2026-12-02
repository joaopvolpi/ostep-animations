"""Preview sheet for the episode-18 paging props.

    python -m manim -ql -s ostep_lib/props/p18_preview.py P18PropSheet   # still: every prop
    python -m manim -ql ostep_lib/props/p18_preview.py P18Demo           # short video: the animations
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from manim import *  # noqa: E402,F401
from ostep_lib import *  # noqa: E402,F401


def _world():
    a = PagedAddressSpace().move_to([-5.2, 1.3, 0])
    m = PagedPhysMem().move_to([-1.6, 1.2, 0])
    for vp, pf in ((0, 3), (1, 7), (2, 5), (3, 2)):
        m.place_now(pf, f"page {vp}")
    t = PageTable([(0, 3), (1, 7), (2, 5), (3, 2)]).move_to([1.6, 1.4, 0])
    t8 = PageTable([(0, 3, 1, "r-x"), (1, 7, 1, "rw-"), (2, None, 0, ""), (3, 2, 1, "rw-")],
                   columns=("VPN", "PFN", "valid", "prot"), row_h=0.36).move_to([4.6, 1.4, 0])
    return a, m, t, t8


class P18PropSheet(Scene):
    def construct(self):
        apply_style(self)
        a, m, t, t8 = _world()
        va = BitChip("010101").move_to([-4.0, -1.2, 0])
        pa = BitChip("1110101", split=3, labels=("PFN", "offset"), kind="physical", label_side=DOWN).move_to([-0.2, -1.2, 0])
        names = BitChip("010101", bit_names="Va", show_braces=False).move_to([3.6, -0.7, 0])
        fl = FreeFrameList([1, 4, 6]).move_to([3.6, -1.8, 0])
        x86 = X86PTE(width=9.0, height=0.7, cell=0.36).move_to([0, -3.1, 0])
        self.add(a, m, t, t8, va, pa, names, fl, x86)


class P18Demo(Scene):
    def construct(self):
        apply_style(self)
        a = PagedAddressSpace().move_to([-4.5, 0.6, 0])
        m = PagedPhysMem().move_to([3.0, 0.6, 0])
        fl = FreeFrameList().move_to([-0.6, -2.4, 0])
        self.add(a, m, fl)
        self.play(fl.lift([2, 3, 5, 7]))
        for vp, pf in ((0, 3), (1, 7), (2, 5), (3, 2)):
            self.play(m.place(a.page_tile(vp), pf), fl.take_frame(pf))
        t = PageTable([(0, 3), (1, 7), (2, 5), (3, 2)]).move_to([-0.8, 0.8, 0])
        self.play(FadeIn(t))
        self.play(t.lookup(1))
        self.play(t.clear_lookup())
        self.play(t.add_columns(["valid", "P"], {"valid": [1, 1, 1, 1], "P": [1, 1, 0, 1]}))
        self.play(t.set_bit(2, "P", 1), a.mark_invalid(3))
        va = BitChip("010101", bit_names="Va", show_braces=False).move_to([-0.8, 2.2, 0])
        pa = BitChip("1110101", split=3, labels=("PFN", "offset"), kind="physical", label_side=DOWN).move_to([-0.8, -1.2, 0])
        pa.hide_part("vpn").hide_part("offset")
        self.play(FadeIn(va), FadeOut(fl))
        self.play(va.brace_anims())
        self.play(va.set_bits("010101"))
        self.add(pa)
        self.play(pa.reveal_part("vpn"))
        self.play(va.drop_offset_to(pa))
        self.play(m.store_table(0, t))
        self.play(m.clear_frame(7), FadeOut(va), FadeOut(pa))
        self.wait(0.3)
