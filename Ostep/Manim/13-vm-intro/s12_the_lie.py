import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403


class S12TheLie(Ep13Scene):
    def construct(self):
        stu, prof = self.world("neutral", "explaining")
        asp, arrows = build_s11_end()
        self.add(asp, arrows)
        self.solid(asp)
        # S12.1
        self.say("Now the twist. When we describe this address space, we are describing an abstraction.",
                 FadeOut(arrows), late(0.8, asp.animate(run_time=1.2).scale(0.8).move_to(P3(-3.4, 0.0))))
        # S12.2
        ph = physical_512kb(scale=0.8).move_to(P3(3.0, 0.0))
        self.solid(ph)
        self.say("The program is not really in memory at addresses zero through sixteen kilobytes. "
                 "It's loaded at some arbitrary physical address.", late(1.5, FadeIn(ph)))
        # S12.3
        cp, fly = memory_copy_fly(asp, ph.slice_of("A"), run_time=1.8)
        self.allow_overlap(cp, ph, "the copy lands on A's slice")
        self.say("Look at the 512-kilobyte machine again. Process A is not at zero. It sits at three hundred and twenty kilobytes.",
                 late(2.5, Indicate(ph.address("320KB"), color=CPU_COLOR)), late(3.5, fly), late(4.0, stu.change("surprised")))
        # S12.4
        tags = []
        anims = []
        for k, n in enumerate("BC"):
            s = ph.slice_of(n)
            t = mono_text("0", 18, TEXT).next_to(s, RIGHT, buff=0.12)
            tags.append(t)
            anims.append(late(1.0 + 1.6 * k, Succession(AnimationGroup(glow(ph, n), FadeIn(t)),
                                                        FadeOut(t, run_time=0.4))))
        self.say("B and C are elsewhere. And yet every one of them believes its own memory starts at zero.", *anims)
        # S12.5 / S12.6
        card = crux_card().move_to(P3(0, 0.3))
        self.play(FadeOut(VGroup(cp, asp, ph)), run_time=0.6)
        self.say_crux(card, lead="So here is the crux of it: {q}", dock=True)
        self.remove(*card.get_family())
        self.add(crux_card().strip())
        self.wait(0.3)
