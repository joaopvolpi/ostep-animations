import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403

INV = (0, "-", None)
PT100 = [(1, "r-x", 10), (1, "r-x", 23), INV, INV, (1, "rw-", 80), (1, "rw-", 59)] + [INV] * 10
PT101 = [INV] * 14 + [(1, "rw-", 55), (1, "rw-", 45)]
W3 = [0.5, 0.6, 0.6]


class S16Translate(Ep20Scene):
    def construct(self):
        stu, prof = self.world("curious", "explaining")
        b, vpn, off, pd, pt = bar14_full()
        self.add(b, vpn, off, pd.tints, pd, pt.tints, pt)
        d = page_directory([100] + [None] * 14 + [101], row_h=0.15, font_size=11, widths=(0.55, 0.65)).move_to(P3(-3.4, -0.85))
        t0 = pte_page(PT100, title="PT @ PFN 100", row_h=0.15, font_size=11, widths=W3).move_to(P3(0.0, -0.85))
        t1 = pte_page(PT101, title="PT @ PFN 101", row_h=0.15, font_size=11, widths=W3).move_to(P3(3.3, -0.85))
        for m in (d, t0, t1):
            self.solid(m)
        # S16.1
        self.say("Now fill in real values. The page directory has sixteen entries, and only two are valid.",
                 FadeIn(d, shift=UP * 0.2), late(2.5, AnimationGroup(d.light(0), d.light(15))))
        # S16.2
        a0 = Arrow(d.row_right(0), t0.row_left(0), buff=0.06, stroke_width=3, max_tip_length_to_length_ratio=0.08).set_color(TEXT)
        self.say("The first points to physical page one hundred: the page of the page table for virtual pages zero through fifteen.",
                 d.table.unhighlight_row(15), late(1.2, GrowArrow(a0)), late(1.6, FadeIn(t0, shift=UP * 0.2)))
        # S16.3
        self.say("There, entries zero and one are valid, the code, and four and five, the heap.",
                 d.table.unhighlight_row(0),
                 late(1.0, AnimationGroup(t0.light(0, GREEN_OK), t0.light(1, GREEN_OK))),
                 late(2.6, AnimationGroup(t0.light(4, GREEN_OK), t0.light(5, GREEN_OK))))
        # S16.4
        a1 = CurvedArrow(d.row_right(15) + RIGHT * 0.05, t1.frame.get_corner(DL) + RIGHT * 0.3 + DOWN * 0.05, angle=0.5,
                         tip_length=0.15).set_color(TEXT)
        self.say("The last PDE points to physical page one hundred one: the page for the last sixteen virtual pages, where the final two entries, the stack, are valid.",
                 *[t0.table.unhighlight_row(r) for r in (0, 1, 4, 5)],
                 late(1.5, Create(a1)), late(2.0, FadeIn(t1, shift=UP * 0.2)),
                 late(6.0, AnimationGroup(t1.light(14, GREEN_OK), t1.light(15, GREEN_OK))))
        # S16.5
        chip = AddressChip("0x3F80", kind="virtual").move_to(P3(-4.5, 1.6))
        self.say("Let's translate an address: the very first byte of virtual page two hundred fifty-four.",
                 t1.table.unhighlight_row(14), t1.table.unhighlight_row(15), late(1.5, FadeIn(chip, scale=0.6)))
        self.say("In hex, three-F-eight-zero. In binary: one-one, one-one-one-one, one-zero, zero-zero-zero-zero-zero-zero.",
                 late(1.5, b.set_bits("11111110000000", run_time=3.0)))
        # S16.6
        c15 = label("1111 = 15", 18, DIR_COLOR).next_to(pd.label, DOWN, buff=0.1)
        self.allow_overlap(c15, None, "index value flies down to its row")
        with self.narrate("The top four bits, one-one-one-one, pick entry fifteen of the directory, the last one. It's valid, and points to the page of the page table at frame one hundred one."):
            self.play(Indicate(VGroup(*b.bits[0:4]), color=DIR_COLOR, scale_factor=1.3), run_time=0.9)
            self.play(FadeIn(c15), run_time=0.4)
            self.wait(0.8)
            self.play(c15.animate.scale(0.8).next_to(d.frame, LEFT, buff=0.08).set_y(d.row_center(15)[1]), run_time=1.0)
            self.play(d.light(15), FadeOut(c15), run_time=0.5)
            self.wait(1.6)
            self.play(Indicate(a1, color=DIR_COLOR), run_time=0.9)
        # S16.7
        c14 = label("1110 = 14", 18, PTI_COLOR).next_to(pt.label, DOWN, buff=0.1)
        self.allow_overlap(c14, None, "index value flies down to its row")
        with self.narrate("The next four bits, one-one-one-zero, are fourteen: the next-to-last entry on that page. It's valid, and says virtual page two hundred fifty-four lives in physical page fifty-five."):
            self.play(Indicate(VGroup(*b.bits[4:8]), color=PTI_COLOR, scale_factor=1.3), run_time=0.9)
            self.play(FadeIn(c14), run_time=0.4)
            self.wait(0.6)
            self.play(c14.animate.scale(0.8).next_to(t1.frame, LEFT, buff=0.08).set_y(t1.row_center(14)[1]), run_time=1.0)
            self.play(t1.light(14, PTI_COLOR), FadeOut(c14), run_time=0.5)
            self.wait(2.2)
            self.play(Indicate(t1.table.text_at(14, "PFN"), color=CPU_COLOR, scale_factor=1.6), run_time=0.9)
        # S16.8
        f55 = t1.table.text_at(14, "PFN").copy()
        mid = mono("110111 | 000000", 18, TEXT).move_to(P3(4.6, 1.6))
        res = AddressChip("0x0DC0", kind="physical").move_to(P3(4.6, 1.6))
        self.allow_overlap(f55, None, "the PFN copy flies up to the result")
        with self.narrate("Physical frame fifty-five, shifted left six bits, combined with the offset zero: physical address zero-D-C-zero."):
            self.play(f55.animate.move_to(P3(4.6, 1.6)).scale(2.6), run_time=1.0)
            self.wait(0.8)
            self.play(ReplacementTransform(f55, mid), run_time=0.7)
            self.wait(1.4)
            self.play(ReplacementTransform(mid, res), run_time=0.7)
        # S16.9
        cnt = label("pages allocated: 3 / 16", 22, TEXT).move_to(P3(0, -2.45))
        self.say("And we only allocated three pages instead of sixteen!", stu.change("excited"),
                 FadeOut(a1), late(0.8, FadeIn(cnt)))
        # S16.10
        with self.narrate("One for the directory, two for the pieces of the table that hold valid mappings. For a thirty-two or sixty-four bit address space, the savings are far bigger."):
            self.play(prof.change("proud"), Indicate(d.frame, color=DIR_COLOR, scale_factor=1.02), run_time=0.9)
            self.play(Indicate(VGroup(t0.frame, t1.frame), color=PTI_COLOR, scale_factor=1.02), run_time=0.9)
            self.wait(3.6)
            self.play(FadeOut(VGroup(b, vpn, off, pd.tints, pd, pt.tints, pt, d, t0, t1, a0, chip, res, cnt)), run_time=0.8)
