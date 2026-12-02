import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403


def access_arrow(start, end, n, color):
    ar = Arrow(start, end, buff=0.05, stroke_width=3, tip_length=0.14, color=color)
    tag = Text(str(n), font_size=16, color=color, weight=BOLD)
    tag.next_to(ar.point_from_proportion(0.5), UP, buff=0.06)
    return VGroup(ar, tag)


class S12TooSlow(Ep18Scene):
    def construct(self):
        stu, prof = self.world("confused", "proud")
        cpu = CPU(size=0.8).move_to(P3(1.0, 1.7))
        pa = Process("running", color=CORAL, label=None).scale(0.35)
        place_on(pa, cpu.slot_point())
        ptbr = VGroup(Rectangle(width=0.95, height=0.38).set_fill(mix(KERNEL_COLOR, BG, 0.85), 1).set_stroke(KERNEL_COLOR, 2))
        ptbr.add(Text("PTBR", font_size=16, color=TEXT).move_to(ptbr[0]))
        ptbr.move_to(P3(1.0, 0.75))
        m = phys8(table=True, at=P3(5.0, 0.35), scale=0.72)
        self.solid(cpu, ptbr, m)
        stage = VGroup(cpu, pa, ptbr, m)
        chip = AddressChip("21", color=CORAL, font_size=18).move_to(cpu.get_right() + P3(0.45, -0.3))
        self.allow_overlap(chip, m, "the translated address lands in frame 7")
        # S12.1
        self.say("The tables are big. Now the second problem: they're slow. Back to movl twenty-one, eax.",
                 late(0.8, FadeIn(stage)), late(2.6, FadeIn(chip, scale=0.6)))
        # S12.2
        cnt_l = label("memory accesses:", 20, TEXT)
        cnt_n = mono_text("0", 22, YELLOW)
        cnt = VGroup(cnt_l, cnt_n).arrange(RIGHT, buff=0.15, aligned_edge=DOWN).move_to(P3(1.7, -0.5))
        self.say("Before the hardware can fetch from 117, it has to fetch the right PTE from the page table, in memory.",
                 late(2.0, m.highlight_frame(0, color=KERNEL_COLOR)), late(3.0, m.highlight_frame(7, color=MEM_COLOR)),
                 late(4.0, FadeIn(cnt)))
        # S12.3
        dash = DashedLine(ptbr.get_right(), m.cells[0].get_left() + LEFT * 0.05, dash_length=0.08).set_stroke(KERNEL_COLOR, 2)
        self.allow_overlap(dash, m, "the PTBR points at the table in frame 0")
        with self.narrate("To find the table, the hardware needs a page-table base register, holding the physical address where "
                          "the running process's table starts."):
            self.wait(0.8)
            self.play(self.terms.note("page-table base register"), Indicate(ptbr, color=KERNEL_COLOR), run_time=0.8)
            self.wait(1.0)
            self.play(Create(dash), run_time=0.8)
        # S12.4
        code = CodeWalker(FIG186, font_size=14)
        code.move_to(P3(-6.5, 2.4), aligned_edge=UL)
        if code.width > 6.0:
            code.scale_to_fit_width(6.0).move_to(P3(-6.5, 2.4), aligned_edge=UL)
        bar = code.add_bar(YELLOW, line=1)
        self.solid(code)
        self.say("Then it computes.", prof.change("explaining"), FadeIn(code), late(0.5, FadeIn(bar)), min_time=1.6)
        # S12.5
        r1 = mono_text("010101 & 110000 = 010000", 20, TEXT).move_to(P3(-1.9, -1.2))
        self.say("Mask the address with 0x30, binary one-one-zero-zero-zero-zero, to keep the VPN bits: 21 becomes "
                 "zero-one-zero-zero-zero-zero.", late(1.6, FadeIn(r1, run_time=1.4)))
        # S12.6
        r2 = mono_text("010000 >> 4 = 01", 20, TEXT).move_to(P3(-1.9, -1.75))
        self.say("Shift right by four, the offset's width: page one. The PTE's address is the base register plus the VPN times "
                 "the size of a PTE.", Write(r2, run_time=1.0), late(2.6, code.move_bar(0, 2)))
        # S12.7
        a1 = access_arrow(cpu.get_right() + P3(0.05, 0.15), m.cells[0].get_left(), 1, KERNEL_COLOR)
        self.allow_overlap(a1, m, "access arrow reaches frame 0")
        with self.narrate("Fetch that PTE from memory."):
            self.play(FadeOut(r1), FadeOut(r2), code.move_bar(0, 3), run_time=0.5)
            self.play(GrowArrow(a1[0]), FadeIn(a1[1]), Transform(cnt_n, mono_text("1", 22, YELLOW).move_to(cnt_n)), run_time=0.7)
        # S12.8
        with self.narrate("If it's not valid, raise a segmentation fault. If the protection bits forbid the access, a protection fault."):
            for ln in (4, 5, 6, 7):
                self.play(code.move_bar(0, ln, run_time=0.4))
                if ln in (5, 7):
                    self.play(code.indicate(ln, RED), run_time=0.5)
        # S12.9
        a2 = access_arrow(chip.get_right() + RIGHT * 0.05, m.cells[7].get_left(), 2, MEM_COLOR)
        self.allow_overlap(a2, m, "access arrow reaches frame 7")
        with self.narrate("Otherwise, take the offset, shift the PFN left, glue them together, and then fetch the data."):
            for ln in (9, 10, 11):
                self.play(code.move_bar(0, ln, run_time=0.5))
            self.play(chip.retext("117", "physical"), run_time=0.4)
            self.play(GrowArrow(a2[0]), FadeIn(a2[1]), Transform(cnt_n, mono_text("2", 22, YELLOW).move_to(cnt_n)),
                      chip.animate.move_to(m.cells[7].get_center()), run_time=0.9)
            self.play(FadeOut(chip), run_time=0.3)
        # S12.10
        self.say("So one load became two memory accesses.", stu.change("frustrated"),
                 late(0.5, AnimationGroup(Indicate(a1[0], color=KERNEL_COLOR), Indicate(a2[0], color=MEM_COLOR))))
        # S12.11
        x2 = Text("× 2", font_size=40, color=KERNEL_COLOR).move_to(P3(1.7, -1.3))
        with self.narrate("For every memory reference. Every instruction fetch, every load, every store. That will likely slow "
                          "the process down by a factor of two or more."):
            self.play(prof.change("worried"), run_time=0.6)
            self.wait(4.0)
            self.play(FadeIn(x2, scale=1.4), run_time=0.5)
            self.wait(1.4)
            self.play(FadeOut(VGroup(code, bar, stage, a1, a2, cnt, dash, x2)), run_time=0.7)
