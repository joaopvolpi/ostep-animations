"""Preview: python -m manim -ql -s ostep_lib/props/p20_preview.py P20PropSheet"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from manim import *  # noqa: E402,F401,F403
from ostep_lib import *  # noqa: E402,F401,F403


class P20PropSheet(Scene):
    def construct(self):
        apply_style(self)
        d = page_directory([201, None, None, 204], pdbr=200).move_to([-5.2, 1.6, 0])
        p = pte_page([(1, "rx", 12), (1, "rx", 13), (0, "-", None), (1, "rw", 100)], title="PT @ PFN 201",
                     widths=[0.6, 0.6, 0.8]).move_to([-2.6, 1.6, 0])
        mmu = SegmentMMU().move_to([1.2, 1.6, 0])
        for i, (b, n) in enumerate((("0x100", 3), ("0x200", 2), ("0x300", 2))):
            mmu.base_vals.submobjects[i] = Text(b, font_size=16).move_to(mmu.bases[i])
            mmu.bound_vals.submobjects[i] = Text(str(n), font_size=16).move_to(mmu.bounds[i])
        bill = BillCard(["bigger pages → internal frag.", "hybrid → rigid segments"], old=1).move_to([5.2, 1.6, 0])
        inv = InvertedTable([(PROCESS_COLORS[0], "VPN 0"), None, (PROCESS_COLORS[1], "VPN 3")]).move_to([-5.2, -1.6, 0])
        for k in range(3):
            inv.dots[k].set_opacity(1)
        bits = AddressBits(14).move_to([-0.8, -0.9, 0])
        bits.set_bits_now("11111110000000")
        pd = index_brace(bits.cells_for(13, 10), "PD index", DIR_COLOR, buff=0.28)
        pt = index_brace(bits.cells_for(9, 6), "PT index", PTI_COLOR, buff=0.28)
        minis = VGroup(mini_linear(), mini_tree(), mini_segments(), mini_inverted(), mini_seesaw(), mini_bigpage()).arrange(RIGHT, buff=0.4)
        minis.move_to([1.5, -2.8, 0])
        self.add(d, p, mmu, bill, inv, bits, pd.tints, pd, pt.tints, pt, minis)
