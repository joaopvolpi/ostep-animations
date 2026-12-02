import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403


class S02Crux(Ep20Scene):
    def construct(self):
        stu, prof = self.world("surprised", "worried", mode="dialogue", strip=False)
        card = crux_card().move_to(P3(0, 0.4))
        # S02.1 / S02.2
        self.say_crux(card, *host_mode_anims(stu, prof, "corner", run_time=0.8), late(0.9, stu.change("curious")),
                      lead="So here's what we need to figure out: {q}", dock=True, hold=0.3)
        finish_strip(self, card)
        # S02.3
        b = BillCard([], width=2.6).move_to(P3(0, 0.2))
        with self.narrate("Notice that last question. Every trick we're about to see will cost us something. Keep an eye on the bill."):
            self.play(prof.change("explaining"), FadeIn(b, scale=0.7), run_time=0.8)
            self.wait(2.6)
            self.play(Wiggle(b, scale_value=1.08, rotation_angle=0.04 * TAU), run_time=0.8)
            self.play(FadeOut(b, scale=0.5, shift=RIGHT * 3), run_time=0.7)
