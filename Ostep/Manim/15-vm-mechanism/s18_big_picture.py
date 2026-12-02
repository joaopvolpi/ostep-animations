import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403


def mini_as(color, x):
    a = address_space_16kb(owner_color=color, addresses=False).scale(0.42).move_to(P3(x, 0.4))
    z = mono_text("0", 14, DIM).next_to(a.cells.get_corner(UL), LEFT, buff=0.08)
    return VGroup(a, z)


class S18BigPicture(Ep15Scene):
    def construct(self):
        stu, prof = self.world("excited", "proud")
        split = IllusionSplit(at=0)
        glyph = VGroup(Circle(radius=0.22).set_fill(BG, 1).set_stroke(CPU_COLOR, 3), Text("<", font_size=26, color=CPU_COLOR, weight=BOLD))
        glyph[1].move_to(glyph[0])
        glyph.move_to(P3(0, 0.4))
        self.allow_overlap(glyph, split, "the MMU glyph sits on the divider")
        # S18.1
        self.say("Step back. This is address translation: the hardware adds a base and compares to a bound on every reference, quickly.",
                 split.draw(), late(1.5, FadeIn(glyph)), stu.change("neutral"), prof.change("explaining"))
        # S18.2
        cols = VGroup(*[mini_as(COL[n], x) for n, x in zip("ABC", (-4.6, -3.2, -1.8))])
        ph = physical_64kb(slots=("OS", "B", "C", "A")).scale(0.9).move_to(P3(3.6, 0.4))
        self.solid(ph, *cols)
        arrows = VGroup()
        for n, colm in zip("ABC", cols):
            slot = ph.slot(ph.names.index(n))
            s = Line(colm[0].get_right() + RIGHT * 0.05, glyph.get_left() + LEFT * 0.02).set_stroke(COL[n], 2.5)
            t = Arrow(glyph.get_right() + RIGHT * 0.02, slot.get_left() + LEFT * 0.75, buff=0, stroke_width=2.5, tip_length=0.12).set_color(COL[n])
            arrows.add(VGroup(s, t))
        for ar in arrows:
            self.allow_overlap(ar, None, "translation arrows converge on the MMU glyph and cross the divider")
        self.say("The result is the illusion we promised: each process has a private address space starting at zero, while many of them "
                 "really sit in one memory, at different places. All of it transparent to the process.",
                 late(0.5, FadeIn(cols)), late(1.5, FadeIn(ph)), late(3.0, AnimationGroup(*[Create(a) for a in arrows], lag_ratio=0.4)))
        # S18.3
        scr = Arrow(cols[1][0].get_right() + DOWN * 0.3, glyph.get_left() + LEFT * 0.05 + DOWN * 0.1, buff=0, stroke_width=4,
                    tip_length=0.15).set_color(RED)
        self.allow_overlap(scr, None, "the scribbler runs into the MMU")
        with self.narrate("And it gives us protection. Remember the process that scribbled over everything in episode six? Now it can't."):
            self.wait(2.5)
            self.play(GrowArrow(scr), run_time=0.7)
            self.play(Indicate(glyph, color=RED, scale_factor=1.4), FadeOut(scr, shift=LEFT * 0.3), run_time=0.6)
        # S18.4
        os_part = VGroup(ph.cells[0], ph.texts[0])  # Indicate re-adds it on top: fade it out with the rest
        with self.narrate("If processes could overwrite memory freely, they could overwrite the trap table and take over the system. "
                          "Without protection, the OS wouldn't be in control."):
            self.wait(1.5)
            self.play(Indicate(os_part, color=RED, scale_factor=1.0), run_time=1.0)
            self.wait(2.0)
            self.play(FadeOut(VGroup(split, glyph, cols, ph, arrows, os_part)), run_time=1.0)
        self.remove(os_part, ph)
