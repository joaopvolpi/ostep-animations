import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403


class S13Asid(Ep19Scene):
    def construct(self):
        stu, prof = self.world("excited", "worried", strip=2)
        tb, p1, p2, cold = s12_end()
        self.add(tb, p1, p2, cold)
        self.solid(cold)
        ta = book_tlb(asid=True)
        finish_now(ta.flush())
        self.solid(ta)
        # S13.1
        with self.narrate("So flushing is correct but wasteful. To share the TLB across context switches instead, some "
                          "hardware adds one more field to each entry: an address space identifier, or ASID."):
            self.play(FadeOut(cold), run_time=0.5)
            self.wait(1.5)
            self.play(ReplacementTransform(tb, ta), run_time=1.2)
            self.wait(2.0)
            self.play(self.terms.show("ASID"))
        # S13.2
        note = label("8 bits vs. a 32-bit PID", 18, DIM).next_to(ta.frame, DOWN, buff=0.3)
        self.say("Think of it as a process ID, but shorter. Eight bits, say, instead of thirty-two.",
                 prof.change("explaining"), late(0.8, FadeIn(note)))
        # S13.3
        self.say("Now the two entries are VPN ten, ASID one, frame one hundred, and VPN ten, ASID two, frame one hundred "
                 "seventy. No confusion.",
                 FadeOut(note),
                 late(0.8, ta.set_row(0, ["10", "100", "1", "rwx", "1"], tint=CORAL, colors={4: CORAL}, run_time=0.8)),
                 late(3.0, ta.set_row(2, ["10", "170", "1", "rwx", "2"], tint=MINT, colors={4: MINT}, run_time=0.8)))
        # S13.4
        reg = VGroup(RoundedRectangle(width=2.5, height=0.48, corner_radius=0.08).set_fill(mix(KERNEL_COLOR, BG, 0.85), 1)
                     .set_stroke(KERNEL_COLOR, 2))
        reg_t = mono_text("current ASID: 2", 19).move_to(reg)
        reg.add(reg_t)
        reg.move_to(P3(-3.0, -1.45))
        self.solid(reg)

        def lookup(row):
            c = AddressChip("VPN 10", color=GOLD).move_to(P3(-2.1, ta.frame.get_center()[1]))
            self.mover(c)
            self.play(FadeIn(c, shift=RIGHT * 0.3), run_time=0.4)
            self.play(ta.flash_row(row, HIT, run_time=0.7))
            self.play(FadeOut(c), run_time=0.3)

        with self.narrate("The hardware also needs to know who is running, so on every context switch the OS sets a "
                          "privileged register to the current ASID."):
            self.play(FadeIn(reg, shift=UP * 0.2), stu.change("curious"), run_time=0.6)
            lookup(2)
            self.play(p2.change("ready"), run_time=0.4)
            self.play(p1.change("running"), Transform(reg_t, mono_text("current ASID: 1", 19).move_to(reg_t)), run_time=0.6)
            lookup(0)
        # S13.5
        phys = Memory(cells=6, width=1.0, height=2.4, addresses=False).move_to(P3(5.0, 0.9))
        if hasattr(phys, "title"):
            pass
        fr = phys.cells[2] if hasattr(phys, "cells") else phys
        f_lab = mono_text("101", 18).move_to(fr)
        with self.narrate("One more curiosity. Two entries can point to the same frame: process one maps its page ten, "
                          "process two its page fifty, both to frame one hundred one, both read and execute."):
            self.play(ta.set_row(0, ["10", "101", "1", "r-x", "1"], tint=CORAL, colors={4: CORAL}, run_time=0.8),
                      ta.set_row(2, ["50", "101", "1", "r-x", "2"], tint=MINT, colors={4: MINT}, run_time=0.8))
            self.wait(1.0)
            self.play(FadeIn(phys), FadeIn(f_lab), fr.animate.set_fill(GOLD, 0.35), run_time=0.7)
            a1 = Arrow(ta.cell_center(0, "PFN") + RIGHT * 0.45, fr.get_left() + UP * 0.08, buff=0.05, stroke_width=3,
                       max_tip_length_to_length_ratio=0.08).set_color(CORAL)
            a2 = Arrow(ta.cell_center(2, "PFN") + RIGHT * 0.45, fr.get_left() + DOWN * 0.08, buff=0.05, stroke_width=3,
                       max_tip_length_to_length_ratio=0.08).set_color(MINT)
            self.allow_overlap(a1, ta, "arrows leave the PFN cells across the table")
            self.allow_overlap(a2, ta, "arrows leave the PFN cells across the table")
            self.play(GrowArrow(a1), GrowArrow(a2), run_time=0.8)
        # S13.6
        shared = label("shared code", 16, GOLD).next_to(phys, DOWN, buff=0.15)
        with self.narrate("That is sharing: two processes using one copy of a code page, like a shared library, which "
                          "saves physical memory."):
            self.play(FadeIn(shared), Indicate(VGroup(fr, f_lab), color=GOLD, scale_factor=1.1), run_time=0.8)
            self.wait(3.0)
            self.play(FadeOut(VGroup(ta, p1, p2, reg, phys, f_lab, a1, a2, shared)), run_time=0.8)
