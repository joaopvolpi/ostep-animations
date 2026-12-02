import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403


class S11PDE(Ep20Scene):
    def construct(self):
        stu, prof = self.world("confused", "explaining")
        d, p1, p2, ar, na = tree10()
        self.solid(d)
        self.add(d, p1, p2, ar, na)
        # S11.1
        row0 = VGroup(*d.table.cells[0], *d.table.texts[0])
        call = row0.copy()
        tgt = row0.copy().scale(2.0).move_to(P3(-3.2, -0.5))
        fl = VGroup(label("valid bit", 18, DIM).next_to(tgt[0], DOWN, buff=0.15),
                    label("PFN", 18, DIM).next_to(tgt[1], DOWN, buff=0.15))
        leader = DashedLine(d.row_left(0), tgt.get_corner(UR) + UP * 0.02, dash_length=0.07).set_stroke(DIM, 1.5)
        self.say("Each entry in the directory is a page directory entry, a PDE.",
                 self.terms.note("PDE"), late(0.8, AnimationGroup(Transform(call, tgt), Create(leader), run_time=1.0)),
                 late(1.8, FadeIn(fl)))
        self.say("Minimally, it has a valid bit and a page frame number, just like a page table entry.")
        # S11.2
        valid_rows = (0, 1, 3)
        self.say("But its valid bit means something slightly different. A valid PDE says: at least one of the entries in the page it points to is valid.",
                 late(1.5, Indicate(call[2], color=GREEN_OK, scale_factor=1.4)), late(4.0, Indicate(ar[0], color=GREEN_OK)),
                 late(5.0, AnimationGroup(*[p1.light(r, GREEN_OK) for r in valid_rows])))
        # S11.3
        ghost = VGroup(*[Rectangle(width=2.0, height=0.25).set_fill(GREY, 0.35).set_stroke(DIM, 1) for _ in range(4)]).arrange(DOWN, buff=0)
        ghost.move_to(P3(3.6, (NA_Y[0] + NA_Y[1]) / 2))
        self.allow_overlap(ghost, None, "ghost page fades in behind the [not allocated] tags")
        with self.narrate("An invalid PDE says the whole page is empty, and the rest of the PDE means nothing."):
            self.play(*[p1.table.unhighlight_row(r) for r in valid_rows], Indicate(VGroup(*d.table.cells[1], *d.table.texts[1]), color=DIM, scale_factor=1.0), run_time=0.8)
            self.play(FadeIn(ghost), run_time=0.6)
            self.wait(0.6)
            self.play(FadeOut(ghost), run_time=0.6)
        # S11.4
        self.say("So one invalid PDE replaces a whole page of zeros.", stu.change("excited"),
                 late(1.2, FadeOut(VGroup(call, leader, fl))))
        # S11.5
        self.say("That's the trick.", prof.change("proud"), min_time=1.3)
