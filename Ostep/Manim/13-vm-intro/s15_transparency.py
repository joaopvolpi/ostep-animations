import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403


class S15Transparency(Ep13Scene):
    def construct(self):
        stu, prof = self.world("excited", "proud", strip=True)
        rings, _ = build_rings(0)
        # S15.1
        self.say("So the OS now has a job: virtualize memory, and do it with style.",
                 AnimationGroup(*[Create(r) for r in rings], lag_ratio=0.3, run_time=1.2), prof.change("explaining"))
        # S15.2
        ic, lb = ring_icon(0), ring_label(0)
        self.say("To keep it honest, it needs goals. We'll meet them again and again. The first is transparency.",
                 late(4.2, self.terms.note("transparency")), late(4.2, FadeIn(ic)), late(4.2, FadeIn(lb)))
        # S15.3
        a, pane, ph = build_s15_end()
        pane = pane15(1.0)
        ph0 = phys15(False)
        self.solid(ph0)
        self.say("The virtualization should be invisible to the running program.", FadeIn(a), FadeIn(pane), FadeIn(ph0))
        # S15.4
        self.say("The program shouldn't know that memory is virtualized. It should behave as if it has its own private physical memory.",
                 Transform(pane, pane15(0.15), run_time=1.5))
        # S15.5
        fills = []
        for n in "ABC":
            i = ph0.names.index(n)
            fills.append(AnimationGroup(ph0.cells[i].animate.set_fill(ph.cells[i].get_fill_color(), ph.cells[i].get_fill_opacity()),
                                        ph0.texts[i].animate.set_opacity(1)))
        self.say("Behind the scenes, the OS and the hardware do all the work of multiplexing memory among many jobs, "
                 "and that implements the illusion.", late(1.0, Succession(*fills, run_time=2.4)))
        # S15.6
        self.say('Invisible? I thought "transparent" meant you can see everything.', stu.change("confused"))
        # S15.7
        tk = ring_tick(0)
        self.say('In everyday speech, yes. Here it\'s the opposite: the illusion must not be visible to the program. '
                 "A transparent window; you don't see the glass.",
                 late(4.0, Succession(Transform(pane, pane15(1.0), run_time=0.4), Transform(pane, pane15(0.05), run_time=1.0))),
                 late(6.0, GrowFromCenter(tk)))
