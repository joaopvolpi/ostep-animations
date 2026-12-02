import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403


class S09Hardware(Ep19Scene):
    def construct(self):
        stu, prof = self.world("curious", "thinking")
        cpu, box, mem, tag, cell, arrow, lock = s09_end()
        finish_now(box.tlb.clear_row(2))
        self.solid(box, mem)
        self.allow_overlap(arrow, None, "pointer from CR3 to the page table")
        opts = VGroup(label("hardware?", 24), label("OS?", 24)).arrange(RIGHT, buff=1.0).move_to(P3(-0.7, -0.8))
        # S09.1
        self.say("So far the hardware did all the work on a miss. But that's a choice, and it brings us to a question every "
                 "TLB must answer: who handles a miss, the hardware or the OS?",
                 FadeIn(cpu), late(0.3, FadeIn(box)), late(0.6, FadeIn(mem)), late(4.5, FadeIn(opts, lag_ratio=0.5)))
        # S09.2
        self.say("In the old days, chips had big, complex instruction sets, called CISC, and their designers didn't much "
                 "trust those sneaky OS people.", FadeOut(opts), late(1.5, FadeIn(tag)), late(3.5, prof.change("happy")))
        # S09.3
        chip = AddressChip("8 | 4").move_to(cpu_out(cpu))
        self.mover(chip)
        path = DashedLine(box.exit_point(), mem.frame(0).get_left() + UP * 0.08, dash_length=0.08).set_stroke(DIM, 2)
        self.allow_overlap(path, None, "walk path")
        with self.narrate("So the hardware handled the miss entirely. That's a hardware-managed TLB."):
            self.play(self.terms.note("hardware-managed TLB"))
            self.play(FadeIn(chip, scale=0.6), run_time=0.3)
            self.play(chip.animate.move_to(box.entry_point() + LEFT * 0.55), run_time=0.4)
            self.play(box.tlb.search(None, run_time=0.5), Create(path), run_time=0.6)
            self.play(ShowPassingFlash(path.copy().set_stroke(YELLOW, 5), time_width=0.5), run_time=0.8)
        # S09.4
        self.say("To do it, the hardware must know exactly where the page table is, through a page-table base register, "
                 "and its exact format.", late(2.0, FadeIn(cell)), late(2.4, GrowArrow(arrow)), late(4.5, FadeIn(lock)))
        # S09.5
        pill = pte_pill("8 → 5").move_to(mem.frame_center(0))
        self.mover(pill)
        et = ep_tag("→ Ep. 20").next_to(lock, LEFT, buff=0.15)
        with self.narrate("Intel x86 works this way: the register is called CR3, and the table has a fixed format we'll see "
                          "next episode."):
            self.play(Indicate(cell, color=KERNEL_COLOR), run_time=0.6)
            self.play(FadeIn(pill), frame_flash(mem, 0, YELLOW), run_time=0.4)
            self.play(pill.animate.move_to(box.tlb.row_rects[2].get_center()), run_time=0.8)
            self.play(FadeOut(pill), box.tlb.set_row(2, ("8", "5")), FadeOut(path), FadeIn(et), run_time=0.5)
            trip(self, chip, box, mem, 2, "8", "5", rt=0.9)
            self.play(FadeOut(et), run_time=0.3)
