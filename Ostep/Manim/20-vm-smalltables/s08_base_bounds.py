import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403


class S08BaseBounds(Ep20Scene):
    def construct(self):
        stu, prof = self.world("curious", "proud")
        a, labs, fr = as16_s07_end()
        self.solid(a)
        segs7 = seg_tables7()
        self.add(a, labs, fr, *segs7)
        mmu = SegmentMMU(width=3.6, row_h=0.6).move_to(P3(-2.6, 0.95))
        segs8 = seg_tables8()
        # S08.1
        self.say("How does the hardware find those three tables? With the segment registers we already have, but with a new job.",
                 FadeOut(VGroup(a, labs, fr)), late(0.6, FadeIn(mmu)),
                 late(1.0, AnimationGroup(*[ReplacementTransform(g7, g8) for g7, g8 in zip(segs7, segs8)], run_time=1.2)))
        # S08.2
        arrows = VGroup(*[Arrow(np.array([mmu.box.get_right()[0], mmu.bases[i].get_center()[1], 0]),
                                g.ft.frame.get_left(), buff=0.08, stroke_width=3, max_tip_length_to_length_ratio=0.1).set_color(KERNEL_COLOR)
                          for i, g in enumerate(segs8)])
        self.say("In segmentation, the base register said where the segment lived in physical memory. In the hybrid, it holds the physical address of the page table of that segment.",
                 late(3.5, AnimationGroup(*[mmu.set_base(i, v) for i, v in enumerate(("0x4000", "0x5000", "0x6000"))], lag_ratio=0.3)),
                 late(6.0, LaggedStart(*[GrowArrow(ar) for ar in arrows], lag_ratio=0.3, run_time=1.2)))
        # S08.3
        self.say("And the bounds register says where that page table ends: how many valid pages the segment has.",
                 late(1.5, AnimationGroup(*[mmu.set_bounds(i, v) for i, v in enumerate(("3", "2", "2"))], lag_ratio=0.3)))
        # S08.4
        chip = AddressChip("code · VPN 4", kind="virtual", font_size=16)
        chip.move_to(np.array([0.25, mmu.bounds[0].get_center()[1], 0]))
        bolt = bolt_glyph(0.35, RED).next_to(mmu.bounds[0], UP, buff=0.02).shift(RIGHT * 0.45)
        with self.narrate("If the code uses pages zero, one and two, its table has exactly three entries and its bounds is three. Go past it, and you get an exception."):
            self.play(Indicate(mmu.bounds[0], color=CPU_COLOR), Indicate(segs8[0].ft, color=CPU_COLOR, scale_factor=1.03), run_time=1.2)
            self.wait(2.2)
            self.play(FadeIn(chip, shift=LEFT * 0.3), run_time=0.4)
            self.play(chip.animate.next_to(mmu.bounds[0], RIGHT, buff=0.05), run_time=0.5)
            self.play(Indicate(mmu.bounds[0], color=RED, scale_factor=1.15), FadeIn(bolt, scale=1.3),
                      chip.animate.shift(RIGHT * 0.5), run_time=0.5)
            self.play(FadeOut(chip), FadeOut(bolt), run_time=0.4)
        # S08.5
        bits = AddressBits(32, cell=0.16, height=0.34, numbers=False, bit_size=11).move_to(P3(-1.8, -1.25))
        seg_b = index_brace(bits.cells_for(31, 30), "Seg", CPU_COLOR, font_size=16, buff=0.05, tint=False)
        vpn_b = index_brace(bits.cells_for(29, 12), "VPN · 18 bits", VPN_COLOR, font_size=16, buff=0.05, tint=False)
        off_b = index_brace(bits.cells_for(11, 0), "offset · 12 bits", TEXT, font_size=16, buff=0.05, tint=False)
        legend = label("01 code · 10 heap · 11 stack", 18, DIM).next_to(bits, UP, buff=0.12)
        self.say("Take a thirty-two bit address with four-kilobyte pages. The top two bits pick the segment: zero-one for code, one-zero for heap, one-one for the stack. The next bits are the VPN, then the offset.",
                 FadeIn(bits), late(0.6, AnimationGroup(FadeIn(seg_b), FadeIn(vpn_b), FadeIn(off_b))), late(3.5, FadeIn(legend)))
        # S08.6
        formula = mono("Base[SN] + VPN × sizeof(PTE)", 22, TEXT).move_to(P3(-1.2, -2.3))
        formula[0:8].set_color(CPU_COLOR)
        with self.narrate("On a TLB miss, the hardware uses the segment bits to choose a base-and-bounds pair, and computes the address of the entry: the base of that segment, plus the VPN times the size of an entry."):
            self.play(bits.set_bits("10" + "0" * 17 + "1" + "0" * 12, run_time=0.8))
            bitmobs = VGroup(*bits.bits)
            self.play(Indicate(VGroup(*bitmobs[:2]), color=CPU_COLOR, scale_factor=1.4), mmu.light(1), run_time=0.9)
            self.wait(1.5)
            self.play(Write(formula), run_time=1.4)
            self.play(Indicate(arrows[1], color=CPU_COLOR), segs8[1].ft.light(1, CPU_COLOR), run_time=0.9)
        # S08.7
        self.say("That's the same formula as a linear page table!", stu.change("curious"))
        # S08.8
        with self.narrate("Almost character for character. The only change is that there are three base registers instead of one. And on a context switch, the OS must reload all three, to point at the new process's tables."):
            self.play(prof.change("happy"), run_time=0.6)
            self.wait(4.2)
            self.play(*[mmu.set_base(i, v) for i, v in enumerate(("0x9000", "0xA000", "0xB000"))], run_time=0.8)
            self.wait(1.8)
            self.play(FadeOut(VGroup(mmu, arrows, bits, bitmobs, seg_b, vpn_b, off_b, legend, formula)),
                      segs8[1].ft.table.unhighlight_row(1), run_time=0.8)
