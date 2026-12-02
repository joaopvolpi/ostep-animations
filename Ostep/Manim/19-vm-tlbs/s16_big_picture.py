import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403


class S16BigPicture(Ep19Scene):
    def construct(self):
        stu, prof = self.world("curious", "thinking", strip=3)
        cpu, box, mem = stage(TLB4_ROWS)
        tlb = box.tlb
        self.solid(box, mem)
        # S16.1
        with self.narrate("So here's the big picture. With a small TLB on the chip, most memory references never touch the "
                          "page table."):
            self.play(FadeIn(cpu), FadeIn(box), FadeIn(mem), run_time=0.8)
            for k, (v, p) in enumerate(TLB4_ROWS + [("6", "3")]):
                c = AddressChip(f"{v} | 4").move_to(cpu_out(cpu))
                self.mover(c)
                self.play(FadeIn(c, scale=0.6), run_time=0.15)
                trip(self, c, box, mem, k % 4, v, p, rt=0.55)
        # S16.2
        self.say("In the common case, a program runs almost as if memory weren't virtualized at all.",
                 late(0.5, mem.cells[0].animate.set_fill(opacity=0.3)), late(0.5, mem.texts[0].animate.set_opacity(0.4)),
                 late(2.0, Circumscribe(box.box, color=HIT, buff=0.02)))
        # S16.3
        scattered = [("12", "7"), ("3", "4"), ("15", "1"), ("1", "6")]
        with self.narrate("But not every program. If a program touches more pages in a short time than the TLB can hold, "
                          "it misses again and again."):
            self.play(mem.cells[0].animate.set_fill(opacity=0.85), mem.texts[0].animate.set_opacity(1), run_time=0.4)
            for k, (v, p) in enumerate(scattered):
                c = AddressChip(f"{v} | 0").move_to(cpu_out(cpu))
                self.mover(c)
                self.play(FadeIn(c, scale=0.6), run_time=0.15)
                self.play(c.animate.move_to(box.entry_point() + LEFT * 0.55), run_time=0.3)
                self.play(tlb.flash_all(MISS, run_time=0.35), frame_flash(mem, 0, YELLOW, run_time=0.35))
                self.play(tlb.set_row(k, (v, p), run_time=0.35))
                self.play(FadeOut(c), run_time=0.15)
        # S16.4
        cov = label("TLB coverage: 4 pages", 18, DIM).move_to(P3(-0.7, -0.45))
        with self.narrate("That's called exceeding the TLB coverage."):
            self.play(self.terms.note("TLB coverage"), FadeIn(cov))
        # S16.5
        cov2 = label("4 big pages: more memory each", 18, DIM).move_to(cov)
        et = ep_tag("→ Ep. 20").next_to(cov2, DOWN, buff=0.15)
        self.say("One fix, for the next episode: bigger pages, so each entry covers more memory. Database systems love this.",
                 late(1.0, Transform(cov, cov2)), late(1.4, FadeIn(et)), late(4.0, FadeOut(et)))
        # S16.6
        card = TipCard(VGroup(), title="TIP: RAM isn't always RAM (Culler's Law)", width=6.0, height=1.25, font_size=20)
        card.move_to(P3(-0.7, -1.2))
        body = label("Unmapped pages cost a TLB miss.", 20).move_to(card.content_center())
        self.say("The book has a law for it, named after David Culler: RAM isn't always RAM.",
                 prof.change("explaining"), FadeOut(cov), late(0.6, card.slide_in()))
        # S16.7
        self.say("Random-access memory sounds like every byte costs the same. With a TLB, a page that isn't mapped right now "
                 "can cost you a lot.", late(2.0, Write(body)))
        # S16.8
        cache = VGroup(RoundedRectangle(width=1.0, height=0.6, corner_radius=0.08).set_fill(CARD_FILL, 1).set_stroke(MEM_COLOR, 2.5))
        cache.add(label("cache", 16, MEM_COLOR).move_to(cache[0]))
        cache.move_to(P3(2.3, 1.0))
        n1 = label("1", 18, CPU_COLOR).next_to(box.box, UP, buff=0.06).shift(RIGHT * 1.3)
        n1.set_y(min(n1.get_y(), 2.35))
        n2 = label("2", 18, CPU_COLOR).next_to(cache, UP, buff=0.08)
        self.say("And one more catch: the TLB sits right in the CPU's path. If the caches are indexed by physical address, "
                 "translation has to happen before every cache access.",
                 card.slide_out(), FadeOut(body), late(1.2, FadeIn(cache)), late(4.0, FadeIn(n1)), late(5.0, FadeIn(n2)))
        # S16.9
        with self.narrate("There are clever ways around it, like caches indexed by virtual address, but that's a story for "
                          "hardware designers."):
            self.wait(4.0)
            self.play(FadeOut(VGroup(cpu, box, mem, cache, n1, n2)), run_time=0.8)
