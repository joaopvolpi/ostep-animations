import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403

SPOKEN = ("External fragmentation: enough free bytes in total, but no single chunk big enough.",
          "The allocator tracks free chunks in a free list, splits them to serve requests, and coalesces them on free.",
          "A header before each chunk stores its size, so free needs only a pointer. The free list itself lives inside the "
          "free space.",
          "Best, worst, first and next fit trade search time against fragmentation.",
          "Segregated lists, slabs and buddies make common cases fast, or coalescing easy.")


class S19Recap(Ep17Scene):
    def construct(self):
        stu, prof = self.world("curious", "proud")
        head, lines, icons = build_recap()
        # S19.1
        self.say("So, today:", FadeOut(self.strip), stu.change("neutral"), late(0.2, prof.change("neutral")),
                 Write(head), min_time=1.6)
        # S19.2 - S19.6
        for t, l, ic in zip(SPOKEN, lines, icons):
            self.say(t, FadeIn(l, shift=RIGHT * 0.1), late(0.4, FadeIn(ic)))
        self.wait(1.5)
