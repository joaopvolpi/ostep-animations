import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403


class S01WorkedBefore(Ep14Scene):
    def construct(self):
        stu, prof = host_pair("corner", "neutral", "neutral")
        self.stu, self.prof = stu, prof
        badge = SectionBadge(BADGE_TEXT, accent=VIRT)
        term = Terminal(width=6.0, height=3.2, font_size=18, prompt="$").move_to(P3(0.8, 0.85))
        # S01.1
        with self.narrate("Our student has written a C program. It compiles. No warnings."):
            self.play(Write(badge), FadeIn(stu), FadeIn(prof), FadeIn(term), run_time=0.8)
            self.play(term.type("gcc -o prog prog.c"), run_time=1.4)
        # S01.2
        ticks = VGroup()
        with self.narrate("Run it once. Correct answer. Run it again. Correct answer. A third time. Correct again."):
            for _ in range(3):
                self.play(term.type("./prog"), run_time=0.6)
                self.play(term.print("42"), run_time=0.3)
                tk = tick_mark(0.22, GREEN_OK, 5).next_to(term.last_line(), RIGHT, buff=0.2)
                ticks.add(tk)
                self.play(GrowFromCenter(tk), run_time=0.3)
                self.wait(0.6)
        # S01.3
        self.say("See? It works.", stu.change("excited"), min_time=1.4)
        # S01.4
        title = Text("friend's laptop", font=MONO_FONT, font_size=16, color=DIM).move_to(term.frame.get_top() + DOWN * 0.22)
        with self.narrate("Then they run it on a friend's laptop."):
            self.play(FadeOut(ticks), term.clear(), FadeIn(title), run_time=0.6)
            self.play(term.type("./prog"), run_time=0.6)
        # S01.5
        with self.narrate("Segmentation fault. But it worked before! It must be the compiler. Or the operating system. Or the professor."):
            self.play(term.print("Segmentation fault", color=RED), run_time=0.3)
            self.play(Wiggle(VGroup(term, title), scale_value=1.02, rotation_angle=0.01 * TAU), run_time=0.6)
            self.play(stu.says("But it worked before!", expression="frustrated"), run_time=0.8)
        # S01.6
        self.say('It\'s almost always the code. And "it worked before" is the most famous last sentence in C.',
                 stu.remove_bubble(), prof.change("happy"))
        # S01.7
        self.say("Today we meet the part of C where those sentences get written: the memory you ask for yourself.",
                 FadeOut(VGroup(term, title)), prof.change("explaining"))
