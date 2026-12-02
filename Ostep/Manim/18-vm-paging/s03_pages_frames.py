import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403


def europe_outline(w=2.2):
    pts = [(-1.0, 0.1), (-0.8, 0.5), (-0.4, 0.45), (-0.2, 0.8), (0.2, 0.7), (0.35, 0.95), (0.7, 0.6), (1.0, 0.65),
           (0.95, 0.15), (1.05, -0.3), (0.6, -0.45), (0.45, -0.8), (0.1, -0.55), (-0.25, -0.75), (-0.5, -0.4),
           (-0.9, -0.5), (-1.05, -0.15)]
    poly = VMobject().set_points_smoothly([P3(x, y) for x, y in pts] + [P3(*pts[0])])
    poly.set_stroke(DISK_COLOR, 2.5).set_fill(DISK_COLOR, 0.12)
    poly.scale_to_fit_width(w)
    return poly


class S03PagesFrames(Ep18Scene):
    def construct(self):
        stu, prof = self.world("curious", "worried")
        a = as4()
        m = phys8(placed=False)
        self.solid(a, m)
        cap_a = label("64-byte address space", 18, DIM).move_to(P3(-3.2, -1.55))
        cap_m = label("128-byte physical memory", 18, DIM).move_to(P3(2.6, -1.7))
        # S03.1
        first = VGroup(a.cells, a.outline, a.addresses[0], a.addresses[-1])
        self.say("Let's start tiny, as the book does. Here's an address space of only sixty-four bytes.",
                 prof.change("explaining"), late(1.2, AnimationGroup(FadeIn(a.cells), Create(a.outline),
                                                                     FadeIn(a.addresses[0]), FadeIn(a.addresses[-1]),
                                                                     FadeIn(cap_a), run_time=1.0)))
        # S03.2
        with self.narrate("Cut it into four equal pieces of sixteen bytes. Each piece is a page: virtual pages zero, one, two and three."):
            self.play(LaggedStart(*[Create(d) for d in a.dividers], lag_ratio=0.3),
                      LaggedStart(*[FadeIn(t) for t in a.addresses[1:4]], lag_ratio=0.3), run_time=1.4)
            self.play(self.terms.note("page"), LaggedStart(*[Write(l) for l in a.labels], lag_ratio=0.3, run_time=1.6))
        self.remove(a.cells, a.outline, a.dividers, a.labels, *a.addresses)
        self.add(a)
        # S03.3
        self.say("Sixty-four bytes? My phone has more than that in a single emoji.", stu.change("surprised"))
        # S03.4
        court = Rectangle(width=0.5, height=0.25).set_fill(DISK_COLOR, 0.7).set_stroke(WHITE, 1.5).move_to(P3(-0.3, 0.7))
        net = Line(court.get_top(), court.get_bottom()).set_stroke(WHITE, 1.5)
        c_lab = label("32-bit", 14, TEXT).next_to(court, DOWN, buff=0.08)
        eu = europe_outline().move_to(P3(-0.3, 0.75))
        e_lab = label("64-bit", 16, DISK_COLOR).next_to(eu, UP, buff=0.08)
        self.allow_overlap(VGroup(court, net, c_lab), eu, "the court sits inside the Europe outline")
        with self.narrate("Real address spaces are thirty-two or sixty-four bits. If a thirty-two-bit address space were a tennis "
                          "court, a sixty-four-bit one would be the size of Europe. Tiny examples are easier to digest."):
            self.play(prof.change("happy"), run_time=0.6)
            self.wait(1.6)
            self.play(FadeIn(VGroup(court, net, c_lab)), run_time=0.6)
            self.wait(1.0)
            self.play(GrowFromCenter(eu), FadeIn(e_lab), run_time=1.0)
        # S03.5
        tmp = Rectangle(width=m.cells.width, height=m.cells.height).move_to(m.cells).set_stroke(MEM_COLOR, 2.5)
        self.say("Physical memory gets the same treatment. Here it is a hundred and twenty-eight bytes, also ridiculously small,",
                 FadeOut(VGroup(court, net, c_lab, eu, e_lab)), late(1.0, AnimationGroup(Create(tmp), FadeIn(m.addresses[0]),
                                                                                    FadeIn(m.addresses[-1]), FadeIn(cap_m))))
        # S03.6
        ghost = a.page_tile(2)
        with self.narrate("cut into eight slots of sixteen bytes. Each slot is a page frame, and each frame can hold exactly one "
                          "virtual page."):
            self.play(Create(m.cells), FadeIn(m.hatches), LaggedStart(*[FadeIn(t) for t in m.addresses[1:-1]], lag_ratio=0.1),
                      LaggedStart(*[FadeIn(t) for t in m.frame_labels], lag_ratio=0.1), run_time=1.6)
            self.remove(tmp)
            self.play(FadeIn(m.texts), self.terms.note("page frame"), run_time=0.8)
            self.remove(m.hatches, m.cells, m.texts, *m.addresses, *m.frame_labels)
            self.add(m)
            self.play(FadeIn(ghost), run_time=0.4)
            self.play(ghost.animate.scale(0.6).move_to(m.frame_center(4)), run_time=1.0)
            self.play(FadeOut(ghost), FadeOut(cap_a), FadeOut(cap_m), run_time=0.6)
