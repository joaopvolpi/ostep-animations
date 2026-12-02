import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403


class S02Crux(Ep14Scene):
    def construct(self):
        stu, prof = self.world("frustrated", "explaining", strip=False, desk=False)
        card = crux_card().move_to(P3(0, 0.4))
        # S02.1 / S02.2
        self.say_crux(card, stu.change("curious"), lead="So, the crux of this interlude: {q}", dock=True, hold=0.4)
        finish_strip(self, card)
        # S02.3
        self.say("This is another interlude: a practical episode, real code, a real interface.", prof.change("explaining"))
        # S02.4
        desk = Desk()
        self.allow_overlap(desk, desk, "desk parts touch by design")
        self.say("Last time we drew the address space: code, heap, stack.", FadeIn(desk.map))
        # S02.5
        with self.narrate("Now we ask how a program actually uses the heap and the stack, and how it gets hurt."):
            self.play(Create(desk.heap_wedge), run_time=0.6)
            self.play(FadeIn(desk.heap, shift=RIGHT * 0.3), run_time=0.7)
            self.play(Create(desk.stack_wedge), run_time=0.6)
            self.play(FadeIn(desk.stack, shift=RIGHT * 0.3), run_time=0.7)
        self.remove(desk.map, desk.heap_wedge, desk.stack_wedge, desk.heap, desk.stack)
        self.add(desk)
