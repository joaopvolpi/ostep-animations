import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403


class S02Crux(Ep19Scene):
    def construct(self):
        stu, prof = self.world("sad", "worried", mode="dialogue", strip=None)
        card = crux_card(1).move_to(P3(0, 0.4))
        # S02.1 / S02.2
        self.play(*host_mode_anims(stu, prof, "corner", run_time=0.8))
        self.say_crux(card, stu.change("curious"), lead="So here is what we need to figure out: {q}", dock=True, hold=0.3)
        finish_strip(self, card, 1)
        # S02.3
        comp = Computer("happy").scale(0.8).move_to(P3(0, -0.4))
        with self.narrate("When the OS wants something to be fast, it usually asks its old friend for help: the hardware."):
            self.play(prof.change("explaining"), run_time=0.6)
            self.wait(1.6)
            self.play(FadeIn(comp, shift=UP * 0.2), run_time=0.7)
            self.play(comp.blink())
            self.wait(0.6)
            self.play(FadeOut(comp), run_time=0.5)
