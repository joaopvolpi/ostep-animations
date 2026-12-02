import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403


class S08Isolation(Ep12Scene):
    def construct(self):
        stu, prof = self.world("frustrated", "explaining", mode="corner")
        r, x, c, xm = build_s07_end()
        self.add(r, x, c, xm)
        # S08.1
        self.say("Why else?", FadeOut(VGroup(r, x, c, xm)), stu.change("curious"), min_time=1.2)
        # S08.2
        boxA, a = iso_box("A", BOX_A)
        boxB, b = iso_box("B", BOX_B, "7")
        self.say("Well, isolation and protection are big deals too.", self.terms.note("isolation"),
                 FadeIn(boxA), FadeIn(a), FadeIn(boxB), FadeIn(b))
        # S08.3
        cellB = boxB.mem.cells[1]
        start = a.get_right() + RIGHT * 0.05 + UP * 0.1
        reach = Arrow(start, cellB.get_left(), buff=0.05, stroke_width=5, tip_length=0.2).set_color(COL["A"])
        seven = boxB.mem.texts[1].copy()
        self.add(seven)
        copy_at = P3(BOX_A[0] - 0.75, BOX_A[1] + 0.85)
        self.say("We don't want one errant program to read,",
                 Succession(GrowArrow(reach, run_time=0.8), seven.animate(run_time=0.8, path_arc=0.6).move_to(copy_at)),
                 prof.change("worried"))
        # S08.4
        self.say("or worse overwrite, some other program's memory, do we?",
                 Succession(Indicate(reach, color=RED, scale_factor=1.0, run_time=0.5),
                            AnimationGroup(boxB.mem.set_content(1, "?!", ), b.change("blocked"))))
        boxB.mem.texts[1].set_color(RED)
        # S08.5
        w, lock = wall(), lock_on_wall()
        self.say("Probably not.",
                 Succession(AnimationGroup(boxB.mem.set_content(1, "7"), b.change("ready"), FadeOut(reach), FadeOut(seven),
                                           stu.change("neutral"), run_time=0.6),
                            AnimationGroup(Create(w), FadeIn(lock, shift=DOWN * 0.3), run_time=0.8)), min_time=2.0)
        # S08.6
        poke = Arrow(start, P3(-0.15, start[1] + 0.25), buff=0, stroke_width=5, tip_length=0.2).set_color(COL["A"])
        self.say("Unless it's a program written by someone you don't like.", stu.change("excited", look_at=a),
                 Succession(GrowArrow(poke, run_time=0.6), AnimationGroup(FadeOut(poke, shift=LEFT * 0.3), lock.wobble())))
        # S08.7
        book = book_icon("Ethics", width=0.55, height=0.72, font_size=16).move_to(P3(-5.2, -0.9))
        plus = Text("+", font_size=36, color=GREEN_OK, weight=BOLD).next_to(book, LEFT, buff=0.1)
        self.say("Hmm. I think we may need to add a class on morals and ethics to your schedule.", prof.change("worried"),
                 FadeIn(VGroup(book, plus), shift=UP * 0.2))
        # S08.8
        tomb = tombstone(base_point(a))
        token = KernelToken(scale=0.6).next_to(tomb, UP, buff=0.05)
        drop = token.copy().shift(UP * 1.0)
        with self.narrate("Maybe we should. But remember, it's not me who taught us that the proper OS response "
                          "to errant behavior is to kill the offending process!"):
            self.play(FadeOut(VGroup(book, plus)), stu.change("excited", look_at=prof), run_time=0.6)
            self.wait(3.0)
            self.play(FadeIn(drop, shift=DOWN * 0.3), run_time=0.4)
            self.play(drop.animate.move_to(token), a.change("zombie"), run_time=0.6)
            self.play(ReplacementTransform(a, tomb), prof.change("surprised"), run_time=0.8)
        self.beat(1.0)
