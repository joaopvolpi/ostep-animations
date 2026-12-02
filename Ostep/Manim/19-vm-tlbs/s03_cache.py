import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403


class S03Cache(Ep19Scene):
    def construct(self):
        stu, prof = self.world("curious", "explaining")
        cpu, box, mem = stage()
        tlb = box.tlb
        self.solid(box, mem)
        shell = VGroup(box.box, box.label)
        table = VGroup(tlb.frame, tlb.row_rects, tlb.seps, tlb.header, tlb.title)
        # S03.1
        with self.narrate("The help is a small piece of hardware inside the chip's memory-management unit, the MMU we met in "
                          "episode fifteen."):
            self.play(FadeIn(cpu), FadeIn(mem), run_time=0.8)
            self.wait(1.2)
            self.play(FadeIn(shell), run_time=0.8)
        self.add(tlb.val_group)
        # S03.2
        with self.narrate("For historical reasons it has a terrible name: the translation-lookaside buffer, or TLB."):
            self.play(Create(table, lag_ratio=0.1), run_time=1.4)
            self.remove(table, tlb.val_group, shell)
            self.add(box)
            self.wait(1.4)
            self.play(self.terms.show("TLB"))
        # S03.3
        self.say("Don't let the name scare you. A TLB is just a cache of popular virtual-to-physical translations. "
                 "A better name would be an address-translation cache.",
                 late(1.5, tlb.set_row(0, ("6", "3"), run_time=0.6)), late(3.0, tlb.set_row(1, ("7", "6"), run_time=0.6)))
        # S03.4
        chip = AddressChip("6 | 4").move_to(cpu_out(cpu))
        self.mover(chip)
        with self.narrate("On every memory reference, the hardware checks the TLB first. If the translation is there, it's "
                          "done in a flash, without touching the page table at all."):
            self.wait(1.2)
            self.play(FadeIn(chip, scale=0.6), run_time=0.3)
            trip(self, chip, box, mem, 0, "6", "3", rt=1.4)
        # S03.5
        self.say("The page table still has every translation. The TLB just keeps the ones we used recently, close to "
                 "the CPU.", late(0.5, frame_flash(mem, 0, YELLOW)),
                 late(3.0, Circumscribe(box.box, color=CPU_COLOR, buff=0.02)))
        # S03.6
        cc = CacheCPU("CPU", size=0.7).move_to(P3(-1.3, -1.25))
        tag = ep_tag("→ Ep. 10").next_to(cc, RIGHT, buff=0.3)
        self.say("Like the CPU cache from the multiprocessor episode? Same trick, different data?",
                 stu.change("curious"), late(0.8, FadeIn(cc)), late(1.2, FadeIn(tag)))
        # S03.7
        self.say("Exactly the same trick. And it matters so much that, in a real sense, TLBs make virtual memory possible.",
                 prof.change("proud"), late(3.5, FadeOut(cc)), late(3.5, FadeOut(tag)))
