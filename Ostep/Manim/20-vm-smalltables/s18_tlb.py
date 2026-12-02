import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403


def mini_table(color, title, n=6):
    r = Rectangle(width=0.9, height=1.0).set_stroke(color, 3).set_fill(BG, 1)
    lines = VGroup(*[Line(r.get_left() + UP * (0.5 - 1.0 * j / n), r.get_right() + UP * (0.5 - 1.0 * j / n)).set_stroke(DIM, 1)
                     for j in range(1, n)])
    t = label(title, 16, color).next_to(r, DOWN, buff=0.08)
    g = VGroup(r, lines, t)
    g.box = r
    return g


def load_tok(text):
    t = label(text, 16, TEXT)
    b = RoundedRectangle(width=t.width + 0.25, height=0.36, corner_radius=0.08).set_fill(mix(MEM_COLOR, BG, 0.85), 1).set_stroke(MEM_COLOR, 2)
    t.move_to(b)
    return VGroup(b, t)


class S18TLB(Ep20Scene):
    def construct(self):
        stu, prof = self.world("curious", "worried")
        tlb = TLBTable(rows=4, row_h=0.3, font_size=16, title="TLB")
        tlb.set_row_now(0, ("7", "21"))
        tlb.set_row_now(1, ("3", "9"))
        tlb.move_to(P3(-2.8, 1.45))
        mem = Rectangle(width=0.9, height=1.8).set_fill(mix(MEM_COLOR, BG, 0.8), 1).set_stroke(MEM_COLOR, 2.5).move_to(P3(4.6, 1.45))
        mem_t = label("memory", 16, DIM).next_to(mem, DOWN, buff=0.08)
        y = tlb.frame.get_center()[1]
        start = P3(-5.3, y)
        hit_path = Line(tlb.frame.get_right(), mem.get_left() + UP * 0.0 * y).set_stroke(GREEN_OK, 3)
        hit_path.put_start_and_end_on(P3(tlb.frame.get_right()[0], y), P3(mem.get_left()[0], y))
        # S18.1
        self.say("Let's put the whole translation back together, with the TLB from last episode.",
                 FadeIn(tlb), FadeIn(VGroup(mem, mem_t)))
        # S18.2
        c1 = AddressChip("VPN 7", kind="virtual").move_to(start)
        with self.narrate("On every memory reference, the hardware first checks the TLB. On a hit, it forms the physical address directly, without touching the page table at all. Exactly as before."):
            self.play(FadeIn(c1, scale=0.6), run_time=0.4)
            self.play(c1.animate.move_to(tlb.entry_point() + LEFT * 0.6), run_time=0.8)
            self.play(tlb.flash_row(0), run_time=0.6)
            self.play(Create(hit_path), c1.animate.move_to(P3(0.9, y)), run_time=0.8)
            self.play(c1.retext("PFN 21"), run_time=0.3)
            self.play(c1.animate.move_to(mem.get_center()), run_time=0.8)
            self.play(FadeOut(c1), hit_path.animate.set_stroke(opacity=0.25), run_time=0.4)
        # S18.3
        pd = mini_table(DIR_COLOR, "page directory").move_to(P3(-0.6, -0.75))
        pt = mini_table(PTI_COLOR, "page of PTEs").move_to(P3(1.9, -0.75))
        l1 = load_tok("load 1").next_to(pd.box, UP, buff=0.12)
        l2 = load_tok("load 2").next_to(pt.box, UP, buff=0.12)
        p1 = DashedLine(P3(tlb.frame.get_center()[0], tlb.frame.get_bottom()[1]), pd.box.get_left() + LEFT * 0.05, dash_length=0.1).set_stroke(RED, 3)
        p2 = DashedLine(pd.box.get_right(), pt.box.get_left(), dash_length=0.1).set_stroke(RED, 3)
        f1 = VGroup(bolt_glyph(0.4, RED), label("fault", 16, RED)).arrange(RIGHT, buff=0.08).next_to(pd.box, LEFT, buff=0.15).shift(DOWN * 0.35)
        f2 = VGroup(bolt_glyph(0.4, RED), label("fault", 16, RED)).arrange(RIGHT, buff=0.08).next_to(pt.box, RIGHT, buff=0.15).shift(DOWN * 0.35)
        c2 = AddressChip("VPN 5", kind="virtual").move_to(start)
        with self.narrate("Only on a TLB miss does it walk the tree: fetch the page directory entry; if it's invalid, raise a fault."):
            self.play(FadeIn(c2, scale=0.6), run_time=0.4)
            self.play(c2.animate.move_to(tlb.entry_point() + LEFT * 0.6), run_time=0.7)
            self.play(tlb.flash_all(), run_time=0.6)
            self.play(Create(p1), FadeIn(pd), run_time=0.8)
            self.play(FadeIn(l1, scale=1.2), run_time=0.4)
            self.play(FadeIn(f1, shift=DOWN * 0.1), run_time=0.4)
            self.play(FadeOut(f1), run_time=0.4)
        # S18.4
        with self.narrate("Then fetch the page table entry; if it's invalid, fault; if the protection bits forbid the access, fault."):
            self.play(Create(p2), FadeIn(pt), run_time=0.8)
            self.play(FadeIn(l2, scale=1.2), run_time=0.4)
            for _ in range(2):
                self.play(FadeIn(f2, shift=DOWN * 0.1), run_time=0.35)
                self.play(FadeOut(f2), run_time=0.35)
        # S18.5
        ins = CurvedArrow(pt.box.get_top() + UP * 0.45, P3(tlb.frame.get_right()[0] + 0.1, tlb.row_right(2)[1]), angle=PI / 4).set_color(GREEN_OK)
        ins_t = label("TLB insert", 16, GREEN_OK).move_to(P3(1.2, 0.75))
        retry = label("retry", 18, CPU_COLOR).next_to(c2, UP, buff=0.15)
        with self.narrate("Otherwise, insert the translation in the TLB, and retry the instruction."):
            self.play(Create(ins), FadeIn(ins_t), run_time=0.8)
            self.play(tlb.set_row(2, ("5", "42"), tint=GREEN_OK), run_time=0.5)
            self.play(FadeIn(retry), Wiggle(c2), run_time=0.6)
            self.play(FadeOut(retry), tlb.flash_row(2), run_time=0.5)
            self.play(c2.animate.move_to(P3(0.9, y)), hit_path.animate.set_stroke(opacity=1), run_time=0.7)
            self.play(c2.retext("PFN 42"), run_time=0.3)
            self.play(c2.animate.move_to(mem.get_center()), run_time=0.6)
            self.play(FadeOut(c2), run_time=0.3)
        # S18.6
        self.say("So the TLB hides the extra cost most of the time.", stu.change("curious"))
        # S18.7
        self.say("Most of the time. The two extra memory accesses only show up on a miss.",
                 prof.change("happy"), late(1.5, AnimationGroup(Indicate(l1, color=RED), Indicate(l2, color=RED))))
        # S18.8
        self.play(FadeOut(VGroup(tlb, mem, mem_t, hit_path, pd, pt, l1, l2, p1, p2, ins, ins_t)), run_time=0.6)
        self.beat(0.3)
