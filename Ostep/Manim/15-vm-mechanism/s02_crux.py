import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403


class S02Crux(Ep15Scene):
    def construct(self):
        stu, prof = self.world("surprised", "happy", mode="dialogue", strip=False)
        card = crux_card().move_to(P3(0, 0.4))
        self.play(*host_mode_anims(stu, prof, "corner", run_time=0.8))
        # S02.1 / S02.2
        self.say_crux(card, stu.change("curious"), lead="Which brings us to the crux: {q}", dock=True, hold=0.4)
        finish_strip(self, card)
        # S02.3 - S02.5
        icons = [stopwatch_icon(0.35), Padlock(size=0.45), hand_icon(0.5)]
        names = ["efficiency", "control", "flexibility"]
        groups = []
        for ic, nm, x in zip(icons, names, (-3.0, 0.0, 3.0)):
            ic.move_to(P3(x, 0.5))
            t = label(nm, 22, TEXT).next_to(ic, DOWN, buff=0.2)
            groups.append(VGroup(ic, t))
        texts = ("Three words in that question. Efficiency: programs run at full speed, which needs hardware help.",
                 "Control: no program touches memory that isn't its own, and no program touches the OS.",
                 "And flexibility: programs use their address space however they like.")
        for k, (t, g) in enumerate(zip(texts, groups)):
            self.say(t, late(0.6 if k else 2.0, FadeIn(g, shift=UP * 0.15)), prof.change("explaining") if k == 0 else Wait(0.1))
        # S02.6
        tag = ep_tag("LDE → Ep. 06").move_to(P3(-1.5, -0.8))
        with self.narrate("That should sound familiar. Efficiency and control: that was the whole story of limited direct execution."):
            self.play(Indicate(groups[0], color=CPU_COLOR, scale_factor=1.05), Indicate(groups[1], color=CPU_COLOR, scale_factor=1.05),
                      FadeIn(tag), run_time=1.0)
            self.wait(2.0)
            self.play(FadeOut(VGroup(*groups, tag)), run_time=0.6)
