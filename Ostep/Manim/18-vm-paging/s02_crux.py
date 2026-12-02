import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403


class S02Crux(Ep18Scene):
    def construct(self):
        stu, prof = self.world("curious", "happy", mode="dialogue", strip=False)
        card = crux_card().move_to(P3(0, 0.4))
        self.play(*host_mode_anims(stu, prof, "corner", run_time=0.8))
        # S02.1 / S02.2
        self.say_crux(card, prof.change("explaining"), lead="So here's what we need to figure out: {q}", dock=True, hold=0.3)
        finish_strip(self, card)
        # S02.3
        sw = stopwatch_icon(0.28).move_to(P3(1.2, -0.6))
        lay = layers_icon(0.6).move_to(P3(-1.2, -0.6))
        t_time = label("time", 22).next_to(sw, DOWN, buff=0.15)
        t_space = label("space", 22).next_to(lay, DOWN, buff=0.15)
        g = VGroup(lay, t_space, sw, t_time)
        with self.narrate("Keep an eye on those last words, space and time. We'll pay for both before the episode is over."):
            self.play(FadeIn(g, shift=UP * 0.15), run_time=0.6)
            self.play(Indicate(lay, color=YELLOW), Indicate(t_space, color=YELLOW), run_time=0.6)
            self.play(Indicate(sw, color=YELLOW), Indicate(t_time, color=YELLOW), run_time=0.6)
            self.play(prof.change("worried"), run_time=0.6)
            self.wait(1.4)
            self.play(FadeOut(g), run_time=0.5)
