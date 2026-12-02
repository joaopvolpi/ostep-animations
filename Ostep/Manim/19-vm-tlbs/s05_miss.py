import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403


class S05Miss(Ep19Scene):
    def construct(self):
        stu, prof = self.world("curious", "explaining")
        cpu, box, mem = stage([("6", "3"), ("7", "6")])
        tlb = box.tlb
        cnt = counter(1)
        self.add(cpu, box, mem, cnt)
        self.solid(box, mem)
        # S05.1
        chip = AddressChip("8 | 4").move_to(cpu_out(cpu))
        self.mover(chip)
        with self.narrate("If the VPN is not there, that is a TLB miss."):
            self.play(cnt.set(0), FadeIn(chip, scale=0.6), run_time=0.4)
            self.play(chip.animate.move_to(box.entry_point() + LEFT * 0.55), run_time=0.5)
            self.play(tlb.search(None, run_time=0.6))
            self.play(self.terms.note("TLB miss"))
        # S05.2
        formula = mono_text("PTBR + VPN × sizeof(PTE)", 18, DIM).move_to(P3(1.55, -0.55))
        arrow = DashedLine(box.exit_point(), mem.frame(0).get_left(), dash_length=0.1).set_stroke(KERNEL_COLOR, 2.5)
        arrow.add_tip(tip_length=0.15)
        self.allow_overlap(arrow, None, "the walk arrow crosses to the page-table frame")
        pill = pte_pill("8 → 5").move_to(mem.frame_center(0))
        self.mover(pill)
        with self.narrate("Now the hardware does the slow thing: it finds the page-table entry, at the page-table base plus "
                          "VPN times the size of an entry, and reads it from memory. That's the extra trip."):
            self.play(Write(formula), run_time=1.0)
            self.play(Create(arrow), run_time=0.8)
            self.wait(2.0)
            self.play(frame_flash(mem, 0, YELLOW), cnt.set(1), run_time=0.6)
            self.play(FadeIn(pill, scale=0.6), run_time=0.4)
            self.play(pill.animate.move_to(tlb.row_rects[2].get_center()), run_time=1.0)
        # S05.3
        with self.narrate("If the entry is valid and the access allowed, it inserts the translation into the TLB, and then "
                          "retries the instruction."):
            self.wait(1.0)
            self.play(FadeOut(pill), tlb.set_row(2, ("8", "5")), run_time=0.6)
            self.wait(0.8)
            self.play(chip.animate(path_arc=0.8).move_to(cpu_out(cpu)), run_time=0.9)
        # S05.4
        self.say("Retries? It runs the same instruction again?", stu.change("surprised"),
                 late(0.8, FadeOut(formula)), late(0.8, FadeOut(arrow)))
        # S05.5
        with self.narrate("Yes, and this time the translation is in the TLB, so it hits. A miss is just a slow detour that "
                          "ends in a hit."):
            self.play(prof.change("explaining"), run_time=0.4)
            trip(self, chip, box, mem, 2, "8", "5", rt=1.4, cnt=cnt)
        # S05.6
        bad = AddressChip("15 | 0").move_to(cpu_out(cpu))
        self.mover(bad)
        badpte = pte_pill("15 → invalid").move_to(mem.frame_center(0))
        self.mover(badpte)
        flag = exception_flag(height=0.55).next_to(box.box, RIGHT, buff=0.15, aligned_edge=UP)
        fault = label("fault", 18, MISS).next_to(flag, RIGHT, buff=0.08)
        with self.narrate("If the page-table entry is invalid, or the access breaks its protection bits, the hardware raises "
                          "a fault instead, and the OS takes over. Same as last episode."):
            self.play(FadeIn(bad, scale=0.6), run_time=0.3)
            self.play(bad.animate.move_to(box.entry_point() + LEFT * 0.55), run_time=0.5)
            self.play(tlb.search(None, run_time=0.5))
            self.play(FadeIn(badpte), frame_flash(mem, 0, YELLOW), run_time=0.5)
            self.play(badpte.animate.move_to(box.exit_point() + RIGHT * 0.9), run_time=0.8)
            self.play(FadeIn(flag, shift=UP * 0.2), FadeIn(fault), run_time=0.5)
            self.wait(1.5)
            self.play(FadeOut(VGroup(bad, badpte, flag, fault)), FadeOut(cnt), run_time=0.6)
