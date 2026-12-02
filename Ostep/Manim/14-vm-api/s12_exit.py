import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403
from s11_leak import build_s11_end  # noqa: E402


class S12Exit(Ep14Scene):
    def construct(self):
        stu, prof = self.world("curious", "explaining")
        d = self.desk
        ch, cw, p, live, ar, comp = build_s11_end(d)
        self.own(p, live, ar)
        self.add(ch, cw, p, live, ar, comp)
        # S12.1
        leaked = VGroup(*[heap_block(d.heap, 2 * k, 2, GOLD) for k in range(4)])
        for b in leaked:
            b.squares.set_fill(DIM, 0.45).set_stroke(DIM, 2)
        self.own(leaked)
        self.say("And in C? My little program never frees anything and it's fine.", FadeOut(cw), FadeOut(comp),
                 stu.change("confused"), late(1.0, LaggedStart(*[FadeIn(b, scale=0.7) for b in leaked], lag_ratio=0.25)))
        # S12.2
        tok = KernelToken(scale=0.5).next_to(d.map, UP, buff=0.04)
        self.own(tok)
        self.say("For a short-lived program, that can be reasonable. When the process dies, the OS takes back all of its pages: "
                 "code, stack, and heap. Nothing is lost for good.", prof.change("neutral"),
                 late(3.0, FadeIn(tok, shift=DOWN * 0.2)), late(5.5, FadeOut(VGroup(leaked, p, live, ar))),
                 late(5.8, Circumscribe(d.map.cells, color=KERNEL_COLOR, buff=0.08)))
        # S12.3
        l1 = label("level 1: the OS", 18, KERNEL_COLOR).move_to(P3(-2.2, 0.25))
        l2 = label("level 2: malloc / free", 18, CPU_COLOR).move_to(P3(0.6, 0.25))
        self.say("There are two levels of management: the OS hands memory to processes and takes it back when they exit. "
                 "The second level lives inside each process, in malloc() and free().",
                 late(1.0, FadeIn(l1, shift=UP * 0.1)), late(5.0, FadeIn(l2, shift=UP * 0.1)))
        # S12.4
        self.say("Still, make freeing a habit. Good habits are what protect you in the long-running program.",
                 prof.change("worried"), late(1.5, FadeOut(VGroup(l1, l2, tok))))
