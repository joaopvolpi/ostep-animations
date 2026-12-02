import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403


class S09AddressSpace(Ep13Scene):
    def construct(self):
        stu, prof = self.world("confused", "worried")
        ph = phys7()
        cpu, q, a7, b7, c7 = build_s07_stage()
        side = VGroup(cpu, q, a7, b7, c7).set_opacity(0.3)
        locks, os_lock = slice_locks(ph)
        old = VGroup(ph, side, locks, os_lock)
        self.add(old)
        # S09.1
        self.say("So the OS needs a better idea.", FadeOut(old), prof.change("explaining"), stu.change("curious"))
        # S09.2
        asp = as16(0)
        self.solid(asp)
        p = proc("A", "ready", 0.7)
        feet_to(p, P3(-2.6, -0.8))
        self.say("Not raw memory, but an easy-to-use picture of memory, one for each program.",
                 Create(asp.cells, run_time=1.2), late(0.6, Create(asp.frame, run_time=0.8)), late(1.2, FadeIn(p)))
        self.add(asp)
        # S09.3
        self.say("We call this abstraction the address space.", self.terms.show("address space"))
        # S09.4
        view = DashedLine(p.get_right() + UP * 0.2, asp.cells.get_left() + LEFT * 0.75, dash_length=0.08).set_stroke(COL["A"], 3)
        self.say("It is the running program's view of memory in the system, and understanding it is the key to "
                 "understanding how memory is virtualized.", Create(view))
        # S09.5
        self.say("What's in it? Everything the program needs. The code: the instructions have to live in memory somewhere.",
                 FadeOut(view), late(2.0, reveal_region(asp, 0)))
        # S09.6
        self.say("And two more things we'll get to in a second.",
                 *[glow(asp, i, MEM_COLOR) for i in (1, 3)])
        # S09.7
        self.say("Let's use a tiny example. Sixteen kilobytes of address space.",
                 asp.addresses[0].animate.set_opacity(1), asp.addresses[4].animate.set_opacity(1))
        # S09.8
        self.say("The book uses tiny examples because the math is easier. The code sits at the top, starting at address zero "
                 "and packed into the first kilobyte.", late(2.5, asp.addresses[1].animate.set_opacity(1)),
                 late(4.0, glow(asp, 0, MEM_COLOR)))
        # S09.9
        br = fixed_bracket(asp)
        self.say("Code is static, so we know it won't need any more room.", FadeIn(br))
