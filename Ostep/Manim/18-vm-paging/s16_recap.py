import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403


class S16Recap(Ep18Scene):
    def construct(self):
        stu, prof = self.world("sad", "worried")
        head, lines, icons = build_recap()
        self.solid(icons)
        # S16.1
        self.say("So, today:", FadeOut(self.strip), stu.change("neutral"), late(0.3, FadeIn(head)), min_time=1.4)
        self.play(prof.change("neutral"), run_time=0.4)
        texts = ("Paging: fixed-size pages in the address space, page frames in physical memory. No external fragmentation, "
                 "lots of flexibility.",
                 "The page table is per process and maps each virtual page number to a physical frame number.",
                 "Translation: split the address into VPN and offset, swap the VPN for the PFN, keep the offset.",
                 "Each PTE carries valid, protection, present, dirty and reference bits.",
                 "The cost: page tables are big, and every reference needs an extra memory access.")
        for k, (tx, l, ic) in enumerate(zip(texts, lines, icons)):
            self.say(tx, FadeIn(l, shift=RIGHT * 0.15), late(0.3, FadeIn(ic)))
        self.wait(1.5)
