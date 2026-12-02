import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403


def mini_term(at):
    t = Terminal(width=2.6, height=0.9, font_size=18, prompt="").move_to(at)
    finish_now(t.print("0x200000"))
    return t


class S14Virtualizing(Ep13Scene):
    def construct(self):
        stu, prof = self.world("curious", "explaining", strip=True)
        stage = VGroup(*build_s13_end())
        self.add(stage)
        a, ph = stage[0], stage[1]
        self.solid(a, ph)
        # S14.1
        self.say("When the OS does this, we say it is virtualizing memory.", self.terms.show("virtualizing memory"))
        # S14.2
        self.say("The program thinks it is loaded at a particular address, with a potentially huge space.",
                 ring_around(a, run_time=1.2))
        # S14.3
        self.say("The reality is quite different.", ring_around(ph, run_time=1.2))
        # S14.4
        self.say("This is the key to every modern computer system.", FadeOut(stage))
        # S14.5
        peach = Peach(0.5).move_to(P3(-1.8, 0.6))
        copies = VGroup(peach.virtual_copy(), peach.virtual_copy())
        tgts = [P3(-3.0, 0.6), P3(-0.6, 0.6)]
        self.say("Same trick as the peach! One real thing, many pretend ones.", stu.change("excited"), FadeIn(peach),
                 *[late(0.8, c.animate(run_time=0.7).move_to(t)) for c, t in zip(copies, tgts)])
        # S14.6
        t1, t2 = mini_term(P3(2.4, 1.0)), mini_term(P3(2.4, -0.2))
        self.say("And the same as the two mem programs that both printed 0x200000: same address, different bytes underneath.",
                 prof.change("proud"), late(0.5, FadeIn(t1)), late(1.2, FadeIn(t2)))
        # S14.7
        self.say("Remember that one?", FadeOut(VGroup(peach, copies, t1, t2)), min_time=1.4)
