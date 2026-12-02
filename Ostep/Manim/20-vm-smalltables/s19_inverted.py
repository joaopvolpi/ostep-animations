import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403


PH19_END = P3(3.0, 0.2)
INV_ENTRIES = [(CORAL, "VPN 0"), (MINT, "VPN 3"), None, (GOLD, "VPN 1"), (CORAL, "VPN 7"), (MINT, "VPN 0"), (GOLD, "VPN 5"), None]


def phys8():
    return PagedPhysMem(n_frames=8, frame_bytes=16, width=0.9, frame_h=0.4, reserved={}, addresses=False,
                        frame_labels=True, font_size=14)


class S19Inverted(Ep20Scene):
    def construct(self):
        stu, prof = self.world("curious", "happy")
        tabs = VGroup()
        for k, (col, nm) in enumerate(((CORAL, "A"), (MINT, "B"), (GOLD, "C"))):
            r = Rectangle(width=0.8, height=2.6).set_stroke(col, 3).set_fill(BG, 1)
            lines = VGroup(*[Line(r.get_left() + UP * (1.3 - 0.26 * j), r.get_right() + UP * (1.3 - 0.26 * j)).set_stroke(DIM, 1)
                             for j in range(1, 10)])
            t = label(nm, 20, col).next_to(r, UP, buff=0.1)
            tabs.add(VGroup(r, lines, t).move_to(P3(-4.6 + k * 1.1, 0.2)))
        # S19.1
        self.say("Multi-level tables aren't the only way out. For even more extreme savings, flip the whole thing around.",
                 late(0.5, LaggedStart(*[FadeIn(t, shift=UP * 0.2) for t in tabs], lag_ratio=0.3)))
        # S19.2
        inv = InvertedTable(INV_ENTRIES, row_h=0.4, width=2.0, title="inverted table").move_to(P3(0.8, 0.2))
        ph = phys8()
        ph.shift(PH19_END + RIGHT * 0.4 - ph.cells.get_center())
        guides = VGroup(*[DashedLine(inv.rows[k].get_right(), ph.cells[k].get_left(), dash_length=0.06).set_stroke(DIM, 1.2, opacity=0.6)
                          for k in range(8)])
        shell = VGroup(inv.rows, inv.frame, inv.title)
        self.solid(inv)
        self.say("Instead of one page table per process, keep a single table for the whole system, with one entry per physical page.",
                 late(0.5, ReplacementTransform(tabs, shell, run_time=1.4)), late(2.5, FadeIn(ph)), late(3.2, Create(guides)))
        self.remove(shell)
        self.add(inv.rows, inv.glows, inv.frame, inv.title)
        # S19.3
        steps = []
        for k, e in enumerate(INV_ENTRIES):
            extra = [ph.fill_frame(k, "", e[0], run_time=0.4)] if e else []
            steps.append(AnimationGroup(inv.fill_row(k), *extra))
        self.say("Each entry says which process is using that page, and which of its virtual pages maps there.",
                 LaggedStart(*steps, lag_ratio=0.3, run_time=3.0))
        self.say("That's an inverted page table.", self.terms.show("inverted page table"))
        # S19.4
        mag = magnifier_icon(0.6).move_to(inv.rows[0].get_left() + LEFT * 0.4)
        with self.narrate("But then to translate, you'd have to search the whole table for the right process and page."):
            self.play(stu.change("confused"), FadeIn(mag), run_time=0.6)
            for k in range(1, 8):
                self.play(mag.animate.move_to(inv.rows[k].get_left() + LEFT * 0.4), run_time=0.35)
            self.play(FadeOut(mag), run_time=0.3)
        # S19.5
        hb = RoundedRectangle(width=2.1, height=0.6, corner_radius=0.1).set_fill(CARD_FILL, 1).set_stroke(CPU_COLOR, 2.5)
        ht = mono("hash(PID, VPN)", 18, TEXT).move_to(hb)
        hbox = VGroup(hb, ht).move_to(P3(-3.0, 0.2))
        harr = Arrow(hbox.get_right(), inv.rows[4].get_left(), buff=0.1, stroke_width=3).set_color(CPU_COLOR)
        ppc = label("e.g. PowerPC", 18, DIM).next_to(hbox, DOWN, buff=0.25)
        self.say("A linear scan would be far too slow. So a hash table is built on top to speed up the lookup. The PowerPC is one example of this design.",
                 prof.change("explaining"), late(2.5, FadeIn(hbox)), late(3.3, GrowArrow(harr)), late(4.0, inv.light(4)),
                 late(6.0, FadeIn(ppc)))
        # S19.6
        self.say("More generally, this is the lesson: page tables are just data structures. You can make them smaller or bigger, faster or slower. Multi-level and inverted tables are just two of the many things one could do.",
                 late(1.0, AnimationGroup(FadeOut(VGroup(inv, guides, hbox, harr, ppc)), run_time=0.8)),
                 late(2.0, ph.animate(run_time=0.8).shift(LEFT * 0.4)))
