import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403


class S02Crux(Ep16Scene):
    def construct(self):
        stu, prof = self.world("surprised", "worried", mode="dialogue", strip=False)
        card = crux_card().move_to(P3(0, 0.4))
        # S02.1 / S02.2
        self.play(*host_mode_anims(stu, prof, "corner", run_time=0.8))
        self.say_crux(card, stu.change("curious"),
                      sub_anims=(late(0.6, prof.change("thinking")),),
                      lead="So here's what we need to figure out: {q}", dock=True, hold=0.4)
        finish_strip(self, card)
        self.wait(0.3)
