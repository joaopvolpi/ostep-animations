import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403


def box(color, at, w=0.9, h=0.6):
    r = Rectangle(width=w, height=h).set_fill(BG, 1).set_stroke(color, 3).move_to(at)
    lines = VGroup(*[Line(r.get_left() + UP * (h / 2 - h * j / 4), r.get_right() + UP * (h / 2 - h * j / 4)).set_stroke(DIM, 1)
                     for j in range(1, 4)])
    g = VGroup(r, lines)
    g.box = r
    return g


class S17Deeper(Ep20Scene):
    def construct(self):
        stu, prof = self.world("excited", "proud")
        # S17.1
        self.say("Is two levels always enough?", stu.change("curious"), min_time=1.4)
        # S17.2
        self.say("Not always. Remember the goal: every piece of the table should fit in one page. That includes the directory.",
                 prof.change("thinking"))
        # S17.3
        b = AddressBits(30, cell=0.3, number_size=10).move_to(P3(0, 1.6))
        vpn = index_brace(b.cells_for(29, 9), "VPN · 21 bits", TEXT, direction=UP, font_size=18, tint=False)
        off = index_brace(b.cells_for(8, 0), "offset · 9 bits", DIM, direction=UP, font_size=18, tint=False)
        self.say("Take a thirty-bit address space with small, five-hundred-twelve-byte pages: a twenty-one bit VPN, and a nine-bit offset.",
                 FadeIn(b), late(3.5, AnimationGroup(FadeIn(vpn), FadeIn(off))))
        # S17.4
        calc = MathTex(r"512\,\text{B} \div 4\,\text{B} = 128\ \text{PTEs per page}", font_size=30).move_to(P3(0, 0.3))
        ptb = index_brace(b.cells_for(15, 9), "PT Index · 7", PTI_COLOR, font_size=16, buff=0.22)
        self.say("A page holds five-hundred-twelve bytes divided by four: one hundred twenty-eight entries. So the page-table index needs seven bits.",
                 late(1.0, Write(calc)), late(5.5, AnimationGroup(FadeIn(ptb.tints), GrowFromCenter(ptb.brace), FadeIn(ptb.label))))
        # S17.5
        pdb = index_brace(b.cells_for(29, 16), "PD Index · 14", DIR_COLOR, font_size=16, buff=0.22)
        self.say("That leaves fourteen bits for the directory. Two to the fourteen directory entries.",
                 FadeIn(pdb.tints), GrowFromCenter(pdb.brace), FadeIn(pdb.label))
        # S17.6
        page = Rectangle(width=1.0, height=1.3).set_fill(BG, 1).set_stroke(TEXT, 2.5).move_to(P3(-2.0, -0.8))
        pl = label("one page", 16, DIM).next_to(page, DOWN, buff=0.08)
        fan = VGroup(*[Rectangle(width=1.0, height=1.3).set_fill(mix(DIR_COLOR, BG, 0.85), 1).set_stroke(DIR_COLOR, 2)
                       .move_to(page.get_center() + RIGHT * (0.28 * (k + 1)) + UP * (0.04 * (k + 1))) for k in range(8)])
        fl = MathTex(r"2^{14}\ \text{PDEs} = 128\ \text{pages}", font_size=28, color=RED).next_to(fan, RIGHT, buff=0.3)
        self.allow_overlap(fan, None, "a fan of stacked page outlines")
        with self.narrate("That directory doesn't fit in one page. It spans a hundred twenty-eight of them, and our goal vanishes."):
            self.play(FadeOut(calc), FadeIn(VGroup(page, pl)), run_time=0.7)
            self.play(LaggedStart(*[FadeIn(f, shift=RIGHT * 0.2) for f in fan], lag_ratio=0.15, run_time=1.4))
            self.play(Write(fl), Indicate(fan, color=RED, scale_factor=1.02), run_time=1.0)
        # S17.7
        top = box(DIR_COLOR, P3(-3.2, -0.6))
        mids = [box(DIR2_COLOR, P3(-0.6, y)) for y in (0.1, -0.6, -1.3)]
        leaves = [box(PTI_COLOR, P3(2.2, y)) for y in (0.1, -0.6, -1.3)]
        arrs1 = VGroup(*[Arrow(top.box.get_right(), m.box.get_left(), buff=0.06, stroke_width=2.5, max_tip_length_to_length_ratio=0.12).set_color(TEXT) for m in mids])
        arrs2 = VGroup(*[Arrow(m.box.get_right(), l.box.get_left(), buff=0.06, stroke_width=2.5, max_tip_length_to_length_ratio=0.12).set_color(TEXT)
                         for m, l in zip(mids, leaves)])
        tree = VGroup(top, *mids, *leaves, arrs1, arrs2)
        self.say("The fix: do it again. Split the directory into pages, and put another directory on top to point to them.",
                 FadeOut(VGroup(page, pl, fan, fl)), late(1.0, FadeIn(top)), late(2.0, LaggedStart(*[GrowArrow(a) for a in arrs1], lag_ratio=0.2)),
                 late(2.6, LaggedStart(*[FadeIn(m) for m in mids], lag_ratio=0.2)),
                 late(4.0, LaggedStart(*[GrowArrow(a) for a in arrs2], lag_ratio=0.2)),
                 late(4.5, LaggedStart(*[FadeIn(l) for l in leaves], lag_ratio=0.2)))
        # S17.8
        pd0 = index_brace(b.cells_for(29, 23), "PD Index 0", DIR_COLOR, font_size=16, buff=0.22)
        pd1 = index_brace(b.cells_for(22, 16), "PD Index 1", DIR2_COLOR, font_size=16, buff=0.22)
        self.say("Now the VPN splits three ways: PD index zero for the top level, PD index one for the next, then the page-table index. A deeper tree.",
                 late(1.0, AnimationGroup(FadeOut(VGroup(pdb.brace, pdb.label, pdb.tints)), FadeIn(pd0), FadeIn(pd0.tints),
                                          FadeIn(pd1), FadeIn(pd1.tints))),
                 late(2.5, Indicate(top, color=DIR_COLOR, scale_factor=1.05)),
                 late(4.0, Indicate(VGroup(*mids), color=DIR2_COLOR, scale_factor=1.05)),
                 late(5.5, Indicate(VGroup(*leaves), color=PTI_COLOR, scale_factor=1.05)))
        # S17.9
        toks = VGroup(*[label(f"load {k + 1}", 16, CPU_COLOR).next_to(g.box, UP, buff=0.08) for k, g in enumerate((top, mids[0], leaves[0]))])
        with self.narrate("And yes, on a TLB miss, every extra level is one more memory load."):
            self.play(prof.change("worried"), LaggedStart(*[FadeIn(t, scale=1.3) for t in toks], lag_ratio=0.4), run_time=1.4)
            self.wait(1.4)
            self.play(FadeOut(VGroup(b, vpn, off, ptb, ptb.tints, pd0, pd0.tints, pd1, pd1.tints, tree, toks)), run_time=0.8)
