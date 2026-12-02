import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403


class S03LdeMemory(Ep15Scene):
    def stream(self, words, ring=None, run=0.9):
        start = self.cpu.get_right() + RIGHT * 0.15
        for w in words:
            c = AddressChip(w).move_to(start)
            end = self.mem.get_left() + LEFT * 0.6 + UP * 0.2
            if ring is None:
                self.play(FadeIn(c, run_time=0.15), run_time=0.15)
                self.play(c.animate.move_to(end), run_time=run)
            else:
                self.play(FadeIn(c, run_time=0.15), run_time=0.15)
                self.play(c.animate.move_to(ring.get_center()), run_time=run * 0.5)
                self.play(c.retext(w, "physical"), Indicate(ring, color=CPU_COLOR, scale_factor=1.2), run_time=0.2)
                self.play(c.animate.move_to(end), run_time=run * 0.5)
            self.play(FadeOut(c), run_time=0.15)

    def construct(self):
        stu, prof = self.world("curious", "explaining")
        # S03.1
        self.say("So what's the trick? Same as for the CPU?", stu.change("curious"), min_time=2.0)
        # S03.2
        cpu = CPU(size=0.9).move_to(P3(-2.6, 0.9))
        a = proc("A", "running", 0.4)
        place_on(a, cpu.slot_point())
        mem = Memory(cells=6, width=1.2, height=3.0, addresses=False).move_to(P3(3.6, 0.5))
        self.cpu, self.mem = cpu, mem
        self.solid(mem)
        self.say("Same philosophy. Remember limited direct execution: let the program run directly on the hardware, and step in only "
                 "at key moments.", prof.change("explaining"), late(1.0, FadeIn(VGroup(cpu, a, mem))))
        # S03.3
        with self.narrate("For memory, the program just runs. Its instructions fetch, load and store directly, no OS in the way."):
            self.wait(1.2)
            self.stream(["fetch", "load", "store"], run=0.6)
        # S03.4
        ring = Circle(radius=0.35).set_stroke(CPU_COLOR, 4).move_to(P3(0.6, 1.1))
        with self.narrate("But on each of those memory references the hardware quietly steps in. It takes the address the program used, "
                          "and changes it into the address where the data really is. That is address translation."):
            self.play(Create(ring), run_time=0.6)
            self.wait(1.0)
            self.stream(["128", "15K"], ring=ring, run=1.0)
            self.play(self.terms.show("address translation"))
        # S03.5
        tok = KernelToken(scale=0.6).move_to(P3(0.6, -0.6))
        self.say("The hardware alone can't virtualize memory. It only provides the fast, low-level mechanism. The OS has to get involved "
                 "at a few key moments: to set the hardware up, to keep track of which memory is free and which is used, and to step in "
                 "when something goes wrong.", late(2.0, FadeIn(tok, shift=UP * 0.2)),
                 *[late(6.0 + 2.5 * k, ShiftBy(tok, UP * 0.15, run_time=0.3, rate_func=there_and_back)) for k in range(3)])
        # S03.6
        self.say("There's a name for what the hardware does here: interposition. It sits in the middle of an interface, and adds a power "
                 "the client never asked for. Notice that the program doesn't change at all. That's called transparency, and we'll get to it.",
                 prof.change("proud"), late(2.4, self.terms.note("interposition")), late(2.6, Indicate(ring, color=CPU_COLOR, scale_factor=1.2)))
        # S03.7
        self.say("Same recipe as episode six: hardware does the fast part, the OS does the setup and the policing.",
                 late(2.0, FadeOut(VGroup(cpu, a, mem, ring, tok))))
