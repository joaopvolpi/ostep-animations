import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403


class S17Teaser(Ep18Scene):
    def construct(self):
        stu, prof = self.world("neutral", "neutral", strip=False)
        head, lines, icons = build_recap()
        self.solid(icons)
        self.add(head, lines, icons)
        # mini page-table strip: ten accesses, the repeating PT[1] ticks
        frame = Rectangle(width=6.0, height=0.6).set_fill("#202020", 1).set_stroke(DIM, 1.5).move_to(P3(0, 2.0))
        name = label("page table", 14, DIM).next_to(frame, LEFT, buff=0.12)
        ticks = VGroup()
        for k in range(10):
            hi = k % 5 == 1
            b = Rectangle(width=0.16, height=0.1).set_fill("#BDBDBD", 1).set_stroke(width=0)
            b.move_to(P3(-2.7 + 0.6 * k, 2.0 + (0.15 if hi else -0.15)))
            ticks.add(b)
        strip = VGroup(frame, name, ticks)
        self.solid(strip)
        rep = [ticks[k] for k in range(10) if k % 5 != 1]
        # S17.1
        with self.narrate("Half the accesses in that loop were the same page-table entries, again and again. Couldn't the hardware "
                          "just remember them?"):
            self.play(FadeOut(VGroup(head, lines, icons)), *host_mode_anims(stu, prof, "dialogue", run_time=0.8))
            self.play(stu.change("curious"), FadeIn(strip), run_time=0.7)
            self.wait(1.2)
            self.play(*[b.animate.set_fill(YELLOW, 1) for b in rep], run_time=0.6)
        # S17.2
        cc = CacheCPU(label="CPU", size=0.8, n_cells=3).move_to(P3(0, 0.95))
        self.solid(cc)
        with self.narrate("Now you're thinking like a hardware designer. A small, fast memory of recent translations, right inside the chip."):
            self.play(prof.change("proud"), FadeIn(cc), run_time=0.7)
            self.wait(1.2)
            cps = VGroup(rep[0].copy(), ticks[1].copy())
            self.add(cps)
            self.play(cps[0].animate.move_to(cc.cell_point(0)), cps[1].animate.move_to(cc.cell_point(1)), run_time=0.8)
            self.play(FadeOut(cps), cc.set_value(0, "1→4"), cc.set_value(1, "39→7"), run_time=0.6)
        # S17.3
        dot = Dot(radius=0.1, color=VIRT)
        nxt = Text("Next: 19 · TLBs", font_size=40, color=TEXT)
        card = VGroup(dot, nxt).arrange(RIGHT, buff=0.3).move_to(ORIGIN)
        with self.narrate("That's the next episode: the translation lookaside buffer, the TLB."):
            self.play(stu.change("excited"), run_time=0.6)
            self.wait(1.4)
            self.play(FadeOut(VGroup(strip, cc, stu, prof, self.badge)), run_time=0.6)
            self.play(FadeIn(card), run_time=0.6)
        self.wait(2.0)
