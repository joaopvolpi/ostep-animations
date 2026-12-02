import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403


class S05Aside(Ep20Scene):
    def construct(self):
        stu, prof = self.world("excited", "explaining")
        card = AsideCard("A few 4 MB pages next to the 4 KB ones.", title="ASIDE: MULTIPLE PAGE SIZES",
                         width=7.4, height=2.0, font_size=24).move_to(P3(0, 1.15))
        line2 = label("Goal: fewer TLB misses, not smaller tables.", 24, TEXT)
        line1 = card.body
        # S05.1
        self.say("A quick aside. Many processors do support several page sizes, say a few four-megabyte pages next to the four-kilobyte ones.",
                 card.slide_in())
        # S05.2
        tgt1 = line1.copy().move_to(card.content_center() + UP * 0.25)
        line2.move_to(card.content_center() + DOWN * 0.25)
        pill = RoundedRectangle(width=1.5, height=0.42, corner_radius=0.2).set_fill(mix(CPU_COLOR, BG, 0.7), 1).set_stroke(CPU_COLOR, 2)
        pill_t = label("TLB entry", 18, TEXT).move_to(pill)
        pg = VGroup(pill, pill_t).move_to(P3(-2.4, -1.0))
        big = Rectangle(width=2.6, height=1.0).set_fill(mix(MEM_COLOR, BG, 0.8), 1).set_stroke(MEM_COLOR, 2.5).move_to(P3(1.0, -1.0))
        big_t = label("one 4 MB page", 16, DIM).next_to(big.get_corner(UL), DR, buff=0.08)
        chip = RoundedRectangle(width=1.2, height=0.36, corner_radius=0.08).set_fill(MEM_COLOR, 0.8).set_stroke(TEXT, 1.5)
        chip_t = label("DB table", 16, BG).move_to(chip)
        dbc = VGroup(chip, chip_t).move_to(big.get_center() + DOWN * 0.12 + RIGHT * 0.3)
        arr = Arrow(pg.get_right(), big.get_left(), buff=0.1, stroke_width=3).set_color(TEXT)
        diag = VGroup(pg, arr, big, big_t, dbc)
        self.say("But the reason is not to shrink page tables. It's to let a big, busy data structure fit under a single TLB entry, and so suffer fewer TLB misses. Databases love this.",
                 Transform(line1, tgt1, run_time=0.5), late(0.4, FadeIn(line2)),
                 late(2.5, LaggedStart(FadeIn(pg), GrowArrow(arr), FadeIn(VGroup(big, big_t)), FadeIn(dbc, scale=0.8), lag_ratio=0.5, run_time=2.4)))
        # S05.3
        self.say("So bigger pages are not the answer. Our problem won't be solved so simply, alas.",
                 prof.change("worried"), late(2.2, AnimationGroup(FadeOut(VGroup(card, line2), shift=RIGHT * 1.5), FadeOut(diag), run_time=0.7)))
