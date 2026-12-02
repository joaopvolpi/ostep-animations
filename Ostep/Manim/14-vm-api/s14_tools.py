import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403


class S14Tools(Ep14Scene):
    def construct(self):
        stu, prof = self.world("frustrated", "happy")
        term = Terminal(width=4.6, height=1.6, font_size=18, prompt="$").move_to(P3(-0.7, 0.2))
        mag = magnifier_icon(0.5).next_to(term, RIGHT, buff=0.2)
        # S14.1
        with self.narrate("Because mistakes are so common, a whole ecosystem of tools exists to catch them."):
            self.play(FadeIn(term), run_time=0.5)
            self.play(term.type("valgrind ./prog"), run_time=1.2)
        # S14.2
        with self.narrate("Purify and valgrind are two excellent ones."):
            self.play(term.print("Invalid write of size 1", color=RED), run_time=0.3)
            self.play(term.print("definitely lost: 1,024 bytes", color=CPU_COLOR), run_time=0.3)
            self.play(FadeIn(mag), run_time=0.3)
            self.play(mag.animate.shift(DOWN * 0.4), run_time=0.6)
        # S14.3
        self.say("Once you get used to them, you'll wonder how you survived without them.", stu.change("excited"),
                 late(2.0, FadeOut(VGroup(term, mag))))
