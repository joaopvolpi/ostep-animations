import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403


def tall_table():
    rows = [(v, p) for v, p in zip(range(13), (7, 3, None, 12, 9, None, None, 41, None, 5, None, 30, None))]
    t = PageTable(rows, columns=("VPN", "PFN"), row_h=0.3, font_size=16, col_widths=[0.7, 0.7])
    t.move_to(P3(-5.2, 1.0), aligned_edge=UP)
    for r in range(9, 13):
        op = 1 - (r - 8) * 0.2
        for m in (*t.cells[r], *t.texts[r]):
            m.set_opacity(op)
    return t


class S01FourMegabytes(Ep20Scene):
    def construct(self):
        badge = SectionBadge(BADGE_TEXT, accent=VIRT)
        self.badge = badge
        stu, prof = host_pair("dialogue", "neutral", "neutral")
        self.stu, self.prof = stu, prof
        # S01.1
        self.say("Paging is great. Fixed-size pages, no external fragmentation, any page can go anywhere. And now the TLB makes it fast.",
                 Write(badge), FadeIn(stu), FadeIn(prof), late(0.8, stu.change("excited")))
        # S01.2
        bar = BitChip("0" * 32, split=20, labels=("VPN · 20 bits", "offset · 12 bits"), cell=0.2, label_side=DOWN,
                      show_braces=False, font_size=11).move_to(P3(0, 2.05))
        txt = MathTex(r"2^{20}", r"\approx", r"\text{1 million pages}", font_size=34).move_to(P3(0, 0.75))
        self.say("It is great. But let's redo the arithmetic from two episodes ago. A thirty-two bit address space. Four-kilobyte pages. That's about one million virtual pages.",
                 prof.change("thinking"), late(2.8, FadeIn(bar)), late(4.8, bar.brace_anims()), late(7.5, Write(txt)))
        # S01.3
        t = tall_table()
        hdr = VGroup(t.header)
        rows = [VGroup(*t.cells[r], *t.texts[r]) for r in range(13)]
        dots = MathTex(r"\vdots", font_size=30, color=DIM).next_to(t, DOWN, buff=0.05)
        tl = MathTex(r"2^{20}\ \text{PTEs}", font_size=26).next_to(t, UP, buff=0.12)
        self.say("One million entries in the page table.", stu.change("curious"), FadeIn(hdr), FadeIn(tl),
                 LaggedStart(*[FadeIn(r, shift=DOWN * 0.1) for r in rows], lag_ratio=0.15, run_time=2.0), late(1.8, FadeIn(dots)))
        self.add(t)
        # S01.4
        f2 = MathTex(r"2^{20}", r"\times", r"4\,\text{B}", r"=", r"4\,\text{MB}", font_size=34).move_to(txt)
        f2[4].set_color(RED)
        mb = label("4 MB", 22, RED, weight=BOLD)
        mb_box = SurroundingRectangle(mb, buff=0.08, corner_radius=0.05).set_fill(BG, 1).set_stroke(RED, 2)
        tag = VGroup(mb_box, mb).next_to(t, RIGHT, buff=0.12).shift(UP * 0.4)
        self.say("Four bytes per entry. So the page table of a single process is four megabytes.",
                 prof.change("explaining"), late(0.8, TransformMatchingTex(txt, f2)), late(3.0, FadeIn(tag, scale=1.3)))
        # S01.5
        self.say("Per process?", stu.change("surprised"), min_time=1.4)
        # S01.6
        fan = VGroup(*[RoundedRectangle(width=0.8, height=2.4, corner_radius=0.06).set_fill(CARD_FILL, 1).set_stroke(DIM, 2)
                       .move_to(P3(4.7 + 0.2 * k, -0.2 + 0.08 * k)) for k in range(5)])
        self.allow_overlap(fan, fan, "a fan of stacked page-table outlines")
        x100 = label("×100", 26, TEXT).next_to(fan, UP, buff=0.15)
        ro = label("hundreds of MB", 24, RED, weight=BOLD).next_to(fan, DOWN, buff=0.2)
        self.say("Per process. Run a hundred processes, which is not unusual on a modern system, and you've spent hundreds of megabytes of memory just on page tables. Before a single byte of anyone's actual data.",
                 prof.change("worried"), late(1.5, LaggedStart(*[FadeIn(f, shift=RIGHT * 0.2) for f in fan], lag_ratio=0.25, run_time=1.6)),
                 late(2.8, FadeIn(x100)), late(5.5, FadeIn(ro, shift=UP * 0.2)))
        # S01.7
        slow = VGroup(label("too slow", 28, TEXT), tick_mark(0.35), ep_tag("TLB → Ep. 19")).arrange(RIGHT, buff=0.25).move_to(P3(0, 1.5))
        big = label("too big", 28, RED, weight=BOLD).move_to(P3(0, 0.8))
        with self.narrate("Paging left us two problems. Last episode the TLB took care of the first one: speed. Today we tackle the second: page tables are too big. Megabytes of nothing."):
            self.play(FadeOut(VGroup(bar, f2, t, dots, tl, tag, fan, x100, ro)), run_time=0.8)
            self.play(FadeIn(slow[0]), FadeIn(big), run_time=0.6)
            self.wait(1.4)
            self.play(FadeIn(slow[1], scale=1.3), FadeIn(slow[2]), run_time=0.6)
            self.wait(3.2)
            self.play(Indicate(big, color=RED, scale_factor=1.15), run_time=0.9)
            self.wait(0.6)
            self.play(FadeOut(VGroup(slow, big)), run_time=0.6)
