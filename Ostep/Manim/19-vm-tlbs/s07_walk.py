import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403


class S07Walk(Ep19Scene):
    def construct(self):
        stu, prof = self.world("curious", "explaining")
        fig, g = array_grid()
        cells = array_cells(g)
        tlb = tlb_right()
        self.add(fig, cells, tlb)
        self.solid(fig, tlb)
        strip = hm_strip()
        self.solid(strip)
        loop = mono_text("for (i = 0; i < 10; i++) sum += a[i];", 17).move_to(P3(2.6, -1.5))
        # S07.1
        with self.narrate("Now a loop sums the array. To keep it simple, we pretend the only memory accesses are to the array."):
            self.play(Write(loop), run_time=1.5)
            self.play(FadeIn(strip), run_time=0.6)
        cursor = Triangle(fill_color=GOLD, fill_opacity=1, stroke_width=0).rotate(-PI / 2).scale(0.1)
        self.mover(cursor)

        def access(i):
            pos, page = a_pos(g, i)
            tgt = P3(g.numbers_col.get_left()[0] - 0.2, pos[1])
            row, vals = WALK_ROWS[page]
            anims = [cursor.animate.move_to(tgt), Indicate(cells[i], color=YELLOW, scale_factor=1.15)]
            if PATTERN[i]:
                self.play(*anims, tlb.flash_row(row, HIT), strip.stamp(i, True), run_time=0.45)
            else:
                self.play(*anims, tlb.flash_all(MISS), run_time=0.45)
                self.play(tlb.set_row(row, vals), strip.stamp(i, False), run_time=0.45)

        # S07.2
        with self.narrate("a zero: page six is not in the TLB. Miss."):
            cursor.move_to(P3(g.numbers_col.get_left()[0] - 0.2, a_pos(g, 0)[0][1]))
            self.play(FadeIn(cursor), run_time=0.3)
            access(0)
        # S07.3
        with self.narrate("a one: same page, already loaded. Hit! a two: hit."):
            self.wait(0.4)
            access(1)
            self.wait(0.4)
            access(2)
        # S07.4
        with self.narrate("a three: page seven, miss. Then hit, hit, hit."):
            access(3)
            for i in (4, 5, 6):
                access(i)
        # S07.5
        with self.narrate("a seven: page eight, miss. Hit, hit."):
            access(7)
            access(8)
            access(9)
        # S07.6
        self.say("Seven hits out of ten!", stu.change("excited"), strip.pulse(True))
        # S07.7
        ro = MathTex(r"\frac{7}{10} = 70\%", font_size=34, color=TEXT).move_to(P3(2.6, -1.45))
        with self.narrate("A hit rate of seventy percent: hits divided by accesses. And that's the first time the program "
                          "ever touched this array."):
            self.play(prof.change("happy"), FadeOut(loop), FadeOut(cursor), run_time=0.5)
            self.play(self.terms.note("hit rate"))
            self.play(Write(ro), run_time=0.8)
