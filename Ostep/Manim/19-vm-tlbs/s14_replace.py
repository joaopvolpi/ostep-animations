import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403

TLB_AT = P3(-3.4, 0.7)
RING_C = P3(2.6, 1.1)


def page_tile(n):
    sq = RoundedRectangle(width=0.5, height=0.5, corner_radius=0.06).set_fill(mix(GOLD, BG, 0.75), 1).set_stroke(GOLD, 2.5)
    return VGroup(sq, mono_text(str(n), 22).move_to(sq))


def small_tlb(rows=()):
    t = TLBTable(4, ("VPN", "PFN"), col_widths=(1.1, 1.1), row_h=0.36, font_size=20)
    for i, r in enumerate(rows):
        t.set_row_now(i, r)
    return t.move_to(TLB_AT)


PFN = {1: "12", 2: "40", 3: "7", 4: "33", 5: "21"}


class S14Replace(Ep19Scene):
    def construct(self):
        stu, prof = self.world("curious", "explaining", strip=2)
        full = [(str(k), PFN[k]) for k in (1, 2, 3, 4)]
        t = small_tlb(full)
        self.solid(t)
        tile5 = page_tile(5).move_to(P3(1.0, 0.7))
        # S14.1
        with self.narrate("One last issue, the one every cache has. The TLB is small. When it's full and a new translation "
                          "arrives, an old one has to go. That's cache replacement."):
            self.play(FadeIn(t), run_time=0.6)
            self.wait(2.5)
            self.play(FadeIn(tile5, shift=LEFT * 0.4), run_time=0.5)
            self.play(tile5.animate.next_to(t.frame, RIGHT, buff=0.05), run_time=0.5, rate_func=rush_into)
            self.play(tile5.animate.shift(RIGHT * 0.5), t.flash_all(MISS, run_time=0.4), run_time=0.4)
            self.wait(1.0)
        # S14.2 / S14.3
        self.play(FadeOut(t), FadeOut(tile5), FadeOut(self.strip), run_time=0.6)
        card = crux_card(3).move_to(P3(0, 0.4))
        self.say_crux(card, lead="And so, a third crux: {q}", dock=True, hold=0.3)
        finish_strip(self, card, 3)
        # S14.4
        t = small_tlb(full)
        self.solid(t)
        tag = ep_tag("→ Ep. 22").next_to(t.frame, DOWN, buff=0.25)
        with self.narrate("We'll study these policies properly when we get to swapping pages to disk. For now, two classics."):
            self.play(FadeIn(t), run_time=0.6)
            self.play(FadeIn(tag), run_time=0.4)
            self.wait(1.6)
            self.play(FadeOut(tag), run_time=0.4)
        # S14.5
        ages = VGroup(*[label(a, 16, DIM).next_to(t.row_right(i), RIGHT, buff=0.12) for i, a in enumerate("4321")])
        marker = SurroundingRectangle(t.row_rects[0], buff=0.03).set_stroke(CPU_COLOR, 3)
        self.mover(marker)
        with self.narrate("Evict the least-recently-used entry, LRU, betting on locality."):
            self.play(self.terms.note("LRU"))
            self.play(FadeIn(ages), run_time=0.5)
            self.play(Create(marker), run_time=0.5)
        # S14.6
        with self.narrate("Or evict one at random."):
            self.play(marker.animate.move_to(t.row_rects[2]), run_time=0.4)
            self.play(marker.animate.move_to(t.row_rects[1]), run_time=0.4)
        # S14.7
        self.say("Random? That sounds lazy.", stu.change("confused"))
        # S14.8
        ring = VGroup()
        for k in range(5):
            ang = PI / 2 - k * TAU / 5
            ring.add(page_tile(k + 1).move_to(RING_C + 0.95 * np.array([np.cos(ang), np.sin(ang), 0])))
        loop = loop_arrow(0.32, color=DIM).move_to(RING_C)
        s_lru = HitMissStrip(10, cell=0.3, indices=False, label="LRU").move_to(P3(1.3, -0.75))
        s_rnd = HitMissStrip(10, cell=0.3, indices=False, label="random").move_to(P3(1.3, -1.45))
        self.solid(s_lru, s_rnd)
        s_rnd.shift(RIGHT * (s_lru.marks.get_left()[0] - s_rnd.marks.get_left()[0]))
        with self.narrate("Lazy, simple, and sometimes smarter. Take a TLB with four entries, and a loop over five pages."):
            self.play(prof.change("happy"), FadeOut(marker), FadeOut(ages), t.clear_rows(), run_time=0.6)
            self.play(FadeIn(ring, lag_ratio=0.2), FadeIn(loop), run_time=1.0)
            self.play(FadeIn(s_lru), FadeIn(s_rnd), run_time=0.6)
        cursor = Circle(radius=0.36).set_stroke(CPU_COLOR, 4)
        self.mover(cursor)

        def run(strip, evict_choice, rt):
            tlb, age = [None] * 4, [0] * 4
            seq = [1, 2, 3, 4, 5] * 2
            clock = 0
            cursor.move_to(ring[0])
            self.play(FadeIn(cursor), run_time=0.2)
            for k, pg in enumerate(seq):
                clock += 1
                mv = cursor.animate.move_to(ring[pg - 1])
                if pg in tlb:
                    i = tlb.index(pg)
                    age[i] = clock
                    self.play(mv, t.flash_row(i, HIT), strip.stamp(k, True), run_time=rt)
                    continue
                if None in tlb:
                    i = tlb.index(None)
                else:
                    i = evict_choice(tlb, age, k)
                tlb[i], age[i] = pg, clock
                self.play(mv, t.set_row(i, [str(pg), PFN[pg]]), t.flash_row(i, MISS), strip.stamp(k, False), run_time=rt)
            self.play(FadeOut(cursor), run_time=0.2)

        lru = lambda tlb, age, k: int(np.argmin(age))  # noqa: E731
        rnd_plan = {4: 2, 7: 3, 8: 0}   # access index -> evicted row (fixed "random" picks)
        rnd = lambda tlb, age, k: rnd_plan[k]  # noqa: E731
        # S14.9
        with self.narrate("LRU always throws out exactly the page we need next: every access misses."):
            run(s_lru, lru, 0.4)
        # S14.10
        with self.narrate("Random does much better."):
            self.play(t.clear_rows(), run_time=0.3)
            run(s_rnd, rnd, 0.3)
            self.play(s_rnd.pulse(True), run_time=0.6)
            self.wait(0.6)
            self.play(FadeOut(VGroup(t, ring, loop, s_lru, s_rnd)), run_time=0.7)
