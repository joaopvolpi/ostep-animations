import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403


class S17Recap(Ep19Scene):
    def construct(self):
        stu, prof = self.world("curious", "explaining", strip=3)
        head, texts, icons = recap_items()
        # S17.1
        self.say("So, today:", FadeOut(self.strip), stu.change("neutral"), late(0.2, prof.change("neutral")), FadeIn(head))
        lines = ["Paging needs an extra memory access per reference. A TLB, a small hardware cache of translations, removes "
                 "it in the common case.",
                 "On a hit, the PFN comes straight from the TLB. On a miss, the page table is walked, the TLB is updated, and "
                 "the instruction is retried.",
                 "TLBs work because programs have spatial and temporal locality.",
                 "Misses are handled by the hardware, or by an OS trap handler.",
                 "Context switches need a flush or ASIDs; a full TLB needs a replacement policy, like LRU or random."]
        for k, line in enumerate(lines):
            self.say(line, FadeIn(texts[k], shift=RIGHT * 0.2), late(0.4, FadeIn(icons[k])))
        self.beat(1.5)
