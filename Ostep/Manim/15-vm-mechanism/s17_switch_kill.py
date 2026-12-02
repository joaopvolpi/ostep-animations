import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403


class S17SwitchKill(Ep15Scene):
    def construct(self):
        stu, prof = self.world("curious", "explaining")
        ch, rb = build_s16_end()
        self.add(ch, rb)
        rows = [
            ("At some point the timer fires. The hardware moves to kernel mode and jumps to the timer handler.",
             [(1, "timer interrupt"), (1, "move to kernel mode"), (1, "jump to handler")], None),
            ("The OS decides to run B. It calls switch(): save A's registers into A's process structure, including its base and bounds; "
             "restore B's, including B's. Return-from-trap into B.",
             [(0, "handle the trap"), (0, "switch(): save A, restore B"), (0, "(incl. base/bounds)"), (0, "return-from-trap (into B)")], "B"),
            ("The hardware restores B's registers, moves to user mode, and B runs.",
             [(1, "restore registers of B"), (1, "move to user mode"), (2, "Process B runs")], None),
            ("And B executes a bad load: an address outside its bounds. The hardware says no: it moves to kernel mode and jumps to the trap handler.",
             [(2, "execute bad load"), (1, "out of bounds: kernel mode,"), (1, "jump to trap handler")], "bad"),
            ("The OS decides to kill B, deallocates its memory, and frees its entry in the process table.",
             [(0, "kill B, free its memory"), (0, "free process-table entry")], None),
        ]
        # S17.1 - S17.5
        for text, rws, event in rows:
            with self.narrate(text):
                for k, (col, t) in enumerate(rws):
                    red = event == "bad" or t.startswith("kill") or t.startswith("free process")
                    self.play(ch.write_row(col, t, color=RED if red else None), run_time=0.6)
                    if event == "B" and k == 1:
                        self.play(rb.set_value("base", "16 KB"), run_time=0.5)
                    if event == "bad" and k == 0:
                        self.play(rb.highlight("bounds", color=RED), run_time=0.4)
                    self.wait(0.5)
        self.play(rb.unhighlight("bounds"), run_time=0.3)
        # S17.6
        self.say("It's the same dance as episode six, with memory attached!", stu.change("excited"))
        # S17.7
        self.say("Exactly. In most cases the OS just sets up the hardware and lets the process run directly. Only when a process misbehaves "
                 "does the OS have to get involved.", prof.change("proud"), late(3.0, FadeOut(VGroup(ch, rb))))
