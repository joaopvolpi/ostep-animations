import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403


class S05PageTable(Ep18Scene):
    def construct(self):
        stu, prof = self.world("excited", "proud")
        a = as4()
        m = phys8()
        self.solid(a, m)
        self.add(a, m)
        # S05.1
        arrows = VGroup()
        for vp, pf in PLACE.items():
            s = a.cells[vp].get_right() + RIGHT * 0.05
            e = m.cells[pf].get_left() + LEFT * 0.05
            ar = Arrow(s, e, buff=0, stroke_width=3, tip_length=0.15, color=CORAL)
            arrows.add(ar)
        self.allow_overlap(arrows, m, "mapping arrows reach the frames across the address column")
        self.allow_overlap(arrows, arrows, "arrows cross")
        self.say("But if the pages are scrambled, how does anybody find them again?", stu.change("confused"),
                 late(0.8, LaggedStart(*[Create(x) for x in arrows], lag_ratio=0.3, run_time=1.6)))
        # S05.2
        t = table_a(TABLE_MID)
        self.solid(t)
        with self.narrate("The OS writes it down. For each process it keeps a data structure called a page table."):
            self.play(ReplacementTransform(arrows, t), run_time=1.2)
            self.wait(0.8)
            self.play(self.terms.show("page table"))
        # S05.3
        with self.narrate("Its job is to store address translations: for every virtual page, where in physical memory it lives. "
                          "For our process, four entries. Page zero, frame three. Page one, frame seven. Page two, frame five. "
                          "Page three, frame two."):
            self.play(prof.change("explaining"), run_time=0.6)
            self.wait(3.6)
            for vp, pf in PLACE.items():
                self.play(t.highlight_row(vp), a.highlight_page(vp, color=CORAL), m.highlight_frame(pf, color=CORAL), run_time=0.8)
                self.play(t.unhighlight_row(vp), run_time=0.4)
                self.wait(0.3)
        # S05.4
        tb = PageTable([(0, 1), (1, 4), (2, 6)], color=MINT, title="process B").move_to(P3(-0.6, 0.3))
        self.solid(tb)
        self.say("Notice: it's a per-process table. If another process ran, the OS would keep a different page table for it,",
                 FadeOut(a), t.animate.move_to(TABLE_LEFT), late(1.0, FadeIn(tb, shift=UP * 0.1)))
        # S05.5
        with self.narrate("because its virtual pages map to different frames."):
            for r, pf in enumerate((1, 4, 6)):
                self.play(tb.highlight_row(r, color=MINT), m.fill_frame(pf, f"B{r}", MINT), run_time=0.6)
            self.play(*[tb.unhighlight_row(r) for r in range(3)], run_time=0.3)
        # S05.6
        tag = ep_tag("inverted page table → Ep. 20", font_size=17).move_to(P3(-0.8, -1.2))
        with self.narrate("There is one exception we'll touch on later, the inverted page table, but for now: one process, one table."):
            self.wait(1.2)
            self.play(FadeIn(tag), run_time=0.5)
            self.wait(1.6)
            self.play(FadeOut(tb), FadeOut(tag), *[m.clear_frame(pf) for pf in (1, 4, 6)], run_time=0.7)
