import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403


class S04Hit(Ep19Scene):
    def construct(self):
        stu, prof = self.world("curious", "proud")
        cpu, box, mem = stage([("6", "3"), ("7", "6")])
        tlb = box.tlb
        self.add(cpu, box, mem)
        self.solid(box, mem)
        bits = BitChip("01100100", split=4, cell=0.3, label_side=DOWN, font_size=18).move_to(P3(-0.7, -0.75))
        # S04.1
        self.say("So what does the hardware actually do with it? Let's follow one virtual address. First, split it, as we "
                 "did last episode: the virtual page number, the VPN, and the offset inside the page.",
                 prof.change("explaining"), late(1.5, FadeIn(bits, shift=UP * 0.2)))
        # S04.2
        chip = AddressChip("6 | 4").move_to(cpu_out(cpu))
        self.mover(chip)
        with self.narrate("Then look the VPN up in the TLB. If it's there, that is a TLB hit."):
            self.play(ReplacementTransform(bits, chip), run_time=0.9)
            self.play(chip.animate.move_to(box.entry_point() + LEFT * 0.55), run_time=0.6)
            self.play(tlb.search(hit_row=0, run_time=0.8))
            self.play(self.terms.note("TLB hit"))
        # S04.3
        pfn = mono_text("3", 20, MEM_COLOR).move_to(tlb.cell_center(0, "PFN"))
        self.mover(pfn)
        with self.narrate("Take the page frame number from the entry, glue the offset back on, and that's the physical address."):
            self.wait(0.6)
            self.play(pfn.animate.move_to(chip.get_center() + LEFT * 0.2), run_time=0.8)
            self.play(FadeOut(pfn), chip.retext("3 | 4", "physical", run_time=0.5))
            self.wait(1.0)
        # S04.4
        cnt = counter(0)
        with self.narrate("A quick protection check, and memory is accessed. One trip."):
            self.play(chip.animate.move_to(box.exit_point() + RIGHT * 0.55), run_time=0.6)
            self.play(chip.animate.move_to(mem.frame_center(3)), FadeIn(cnt), run_time=0.7)
            self.play(FadeOut(chip), frame_flash(mem, 3, YELLOW), cnt.set(1), run_time=0.5)
