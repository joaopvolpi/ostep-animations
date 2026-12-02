import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403


class S04Sharing(Ep13Scene):
    def construct(self):
        stu, prof = self.world("curious", "explaining")
        col, a3, arrow, tag = build_s03_end()
        self.add(col, a3, arrow, tag)
        self.solid(col)
        cpu, q = cpu4(), queue4()
        a = proc("A", "running", 0.6)
        feet_to(a, cpu.slot_point())
        b, c = proc("B", "ready", 0.6), proc("C", "ready", 0.6)
        q.place(b, c)
        # S04.1
        self.say("So people started to share.", FadeOut(VGroup(col, a3, arrow, tag)),
                 late(0.4, AnimationGroup(FadeIn(cpu), FadeIn(a), FadeIn(q))), min_time=1.6)
        # S04.2
        self.say("First came multiprogramming.", self.terms.note("multiprogramming"), min_time=1.6)
        # S04.3
        tray = blocked_tray()
        with self.narrate("Several programs are ready to run at the same time, and when one stops to wait for an I/O, "
                          "the OS switches to another."):
            self.wait(1.5)
            self.play(a.change("blocked"), run_time=0.5)
            self.play(hop_to(a, BLOCK_FEET, squash=0, run_time=0.7), FadeIn(tray), run_time=0.7)
            q.remove_item(b)
            self.play(hop_to(b, cpu.slot_point(), squash=0, run_time=0.6), run_time=0.6)
            self.play(b.change("running"), q.pack(), run_time=0.6)
        # S04.4
        self.say("The CPU stays busy. Utilization goes up.",
                 Succession(Circumscribe(cpu, color=CPU_COLOR, buff=0.12), Circumscribe(cpu, color=CPU_COLOR, buff=0.12)),
                 stu.change("neutral"))
        # S04.5
        tg = ep_tag("→ Ep. 04").next_to(q.label, RIGHT, buff=0.3)
        self.say("You remember this from the ready queue and the blocked state:", FadeIn(tg, shift=LEFT * 0.2))
        # S04.6
        mm = mini_memory()
        self.say("the same trick that helps the CPU is about to cause trouble for memory.", FadeOut(tg),
                 late(0.8, FadeIn(mm[0])), late(1.6, GrowFromCenter(mm[1])))
