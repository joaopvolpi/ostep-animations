import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403


def mini(color, at):
    r = Rectangle(width=0.9, height=1.6).set_fill(BG, 1).set_stroke(color, 3).move_to(at)
    lines = VGroup(*[Line(r.get_left() + UP * (0.8 - 0.1 * j), r.get_right() + UP * (0.8 - 0.1 * j)).set_stroke(DIM, 0.8)
                     for j in range(1, 16)])
    g = VGroup(r, lines)
    g.box = r
    return g


def row_glow(m, k, color):
    r = m.box
    return Rectangle(width=r.width - 0.04, height=0.1).set_fill(color, 0.8).set_stroke(width=0).move_to(
        r.get_top() + DOWN * (0.1 * k + 0.05))


class S15Indexes(Ep20Scene):
    def construct(self):
        stu, prof = self.world("curious", "explaining")
        b, vpn, off = bar14()
        col = fig204(filled=True)
        tiles, cap = tile_grid()
        self.solid(col)
        self.add(b, vpn, off, col, tiles, cap)
        md = mini(DIR_COLOR, P3(-2.6, -1.45))
        mp = mini(PTI_COLOR, P3(1.6, -1.45))
        mdl = label("directory", 16, DIR_COLOR).next_to(md, LEFT, buff=0.15)
        mpl = label("page of PTEs", 16, PTI_COLOR).next_to(mp, RIGHT, buff=0.15)
        # S15.1
        self.say("Now: how do we take a VPN, and use it to find the right entry? We have to index the directory first, then a page of the page table. So we need two indexes, both cut out of the VPN.",
                 FadeOut(VGroup(col, tiles, cap)), late(3.0, FadeIn(VGroup(md, mdl))), late(5.0, FadeIn(VGroup(mp, mpl))))
        # S15.2
        tag = label("16 entries → 4 bits", 18, TEXT).move_to(P3(-0.5, -1.45))
        self.say("The directory needs one entry for each of the sixteen pages of the page table. Sixteen entries means four bits.",
                 late(1.0, Indicate(md, color=DIR_COLOR, scale_factor=1.05)), late(3.5, FadeIn(tag)))
        # S15.3
        pd = pd_brace14(b)
        f1 = mono("PDEAddr = PageDirBase + PDIndex × sizeof(PDE)", 21, TEXT).move_to(P3(0, 0.3))
        f1[20:27].set_color(DIR_COLOR)
        g1 = row_glow(md, 15, DIR_COLOR)
        self.say("So the top four bits of the VPN are the page-directory index.",
                 FadeOut(tag), FadeIn(pd.tints), GrowFromCenter(pd.brace), FadeIn(pd.label),
                 late(1.5, self.terms.note("page-directory index")))
        self.say("The hardware finds the PDE at the directory's base plus that index times the size of a PDE.",
                 Write(f1, run_time=1.6), late(2.0, FadeIn(g1)))
        # S15.4
        bolt = bolt_glyph(0.4, RED).next_to(md.box, UP, buff=0.05).shift(RIGHT * 0.3)
        arr = Arrow(g1.get_right(), mp.box.get_left() + UP * 0.2, buff=0.08, stroke_width=3).set_color(TEXT)
        with self.narrate("If that PDE is invalid, the access is invalid: raise an exception. If it's valid, we go one level down."):
            self.wait(0.8)
            self.play(FadeIn(bolt, scale=1.3), run_time=0.4)
            self.play(FadeOut(bolt), run_time=0.4)
            self.wait(1.2)
            self.play(GrowArrow(arr), run_time=0.8)
        # S15.5
        pt = pt_brace14(b)
        f2 = mono("PTEAddr = (PDE.PFN << SHIFT) + PTIndex × sizeof(PTE)", 21, TEXT).move_to(P3(0, -0.25))
        f2[25:32].set_color(PTI_COLOR)
        g2 = row_glow(mp, 14, PTI_COLOR)
        self.say("The remaining four bits of the VPN are the page-table index.",
                 FadeIn(pt.tints), GrowFromCenter(pt.brace), FadeIn(pt.label), late(1.2, self.terms.note("page-table index")))
        self.say("The PDE's frame number, shifted into place, plus the page-table index times the size of a PTE, gives the address of the page table entry.",
                 Write(f2, run_time=1.8), late(3.5, FadeIn(g2)))
        # S15.6
        self.play(FadeOut(VGroup(f1, f2, md, mp, mdl, mpl, g1, g2, arr)), run_time=0.6)
        self.beat(0.3)
