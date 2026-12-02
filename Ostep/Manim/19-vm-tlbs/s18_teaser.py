import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403


class S18Teaser(Ep19Scene):
    def construct(self):
        stu, prof = self.world("neutral", "neutral", strip=None)
        head, texts, icons = recap_items()
        self.add(head, texts, icons)
        valid = {0: 3, 1: 6, 11: 2}
        rows = [(v, valid.get(v)) for v in range(12)]
        pt = PageTable(rows, columns=("VPN", "PFN"), row_h=0.16, font_size=11, col_widths=(0.6, 0.6)).move_to(P3(0, 1.15))
        self.solid(pt)
        backs = VGroup()
        for k, col in enumerate((MINT, GOLD)):
            r = Rectangle(width=pt.width, height=pt.height).set_fill(CARD_FILL, 1).set_stroke(col, 2)
            r.move_to(pt.get_center() + (k + 1) * np.array([0.14, 0.1, 0]))
            backs.add(r)
        backs = VGroup(*reversed(backs.submobjects))
        self.allow_overlap(backs, pt, "one page table per process, stacked behind")
        self.solid(backs)
        # S18.1
        with self.narrate("So translation is fast now. Is paging finished?"):
            self.play(FadeOut(VGroup(head, texts, icons)), *host_mode_anims(stu, prof, "dialogue", run_time=0.8))
            self.play(stu.change("curious"), run_time=0.5)
        # S18.2
        with self.narrate("Speed, yes. But remember how big a page table is: one entry for every virtual page, for every "
                          "process. Most of them empty."):
            self.play(prof.change("worried"), run_time=0.5)
            self.play(GrowFromEdge(pt, UP), run_time=1.2)
            self.wait(1.5)
            self.add(backs)
            self.bring_to_back(backs)
            self.play(FadeIn(backs, shift=DL * 0.1), run_time=0.8)
            self.bring_to_front(pt)
        # S18.3
        empty_rows = VGroup(*[pt.row_bgs[r] for r in range(12) if r not in valid])
        self.say("Megabytes of nothing.", stu.change("frustrated"),
                 late(0.4, Indicate(VGroup(*[pt.texts[r][1][0] if len(pt.texts[r][1]) else pt.row_bgs[r] for r in range(12) if r not in valid]), color=DIM, scale_factor=1.1)))
        # S18.4
        dot = Dot(radius=0.1, color=VIRT)
        nxt = Text("Next: 20 · Advanced Page Tables", font_size=40, color=TEXT)
        card = VGroup(dot, nxt).arrange(RIGHT, buff=0.3).move_to(ORIGIN)
        with self.narrate("Next time we shrink them: advanced page tables."):
            self.play(prof.change("proud"), run_time=0.6)
            self.wait(0.8)
            self.play(FadeOut(VGroup(pt, backs, stu, prof, self.badge)), run_time=0.6)
            self.play(FadeIn(card), run_time=0.6)
        self.wait(2.0)
