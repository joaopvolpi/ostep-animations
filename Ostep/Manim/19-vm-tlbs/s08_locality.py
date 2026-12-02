import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403


class S08Locality(Ep19Scene):
    def construct(self):
        stu, prof = self.world("excited", "happy")
        fig, g, cells, tlb, strip = walked_state()
        ro = readout70()
        self.add(fig, cells, tlb, strip, ro)
        self.solid(fig, tlb, strip)
        # S08.1
        self.say("But why seventy? Where do all the hits come from?", stu.change("curious"), late(0.8, FadeOut(ro)))
        # S08.2
        groups = [range(0, 3), range(3, 7), range(7, 10)]
        with self.narrate("From the way the array is laid out. Its elements sit right next to each other, so they share "
                          "pages, and only the first access to each page misses."):
            self.play(strip.regroup([3, 4, 3], gap=0.22), run_time=0.8)
            braces = VGroup()
            for k, gr in enumerate(groups):
                mk = VGroup(*[strip.marks[i] for i in gr])
                b = Brace(mk, DOWN, buff=0.06).set_color(DIM)
                t = label(f"page {6 + k}", 16, DIM).next_to(b, DOWN, buff=0.04)
                braces.add(VGroup(b, t))
            for k in range(3):
                self.play(FadeIn(braces[k]), pulse_rect(g, g.cells[6 + k], GOLD), run_time=0.6)
            self.wait(1.0)
        # S08.3
        with self.narrate("That is spatial locality: if a program touches address x, it will probably soon touch memory near x."):
            self.wait(1.0)
            self.play(self.terms.show("spatial locality"))
        # S08.4
        out1 = SurroundingRectangle(VGroup(g.cells[6], g.cells[7]), buff=0.02).set_stroke(YELLOW, 3)
        out2 = SurroundingRectangle(VGroup(g.cells[8], g.cells[9]), buff=0.02).set_stroke(YELLOW, 3)
        self.allow_overlap(out1, None, "outline around two page rows")
        self.allow_overlap(out2, None, "outline around two page rows")
        lab32 = label("32-byte pages", 16, YELLOW).next_to(out1, RIGHT, buff=0.15)
        self.say("Page size matters too. With pages twice as big, thirty-two bytes, the same loop would miss even less.",
                 FadeOut(braces), late(1.5, Create(out1)), late(1.5, Create(out2)), late(1.8, FadeIn(lab32)),
                 late(3.5, strip.stamp(3, True)))
        # S08.5
        lab4k = label("4 KB page: 1 miss per 1024 ints", 18, DIM).move_to(P3(2.6, -1.4))
        self.say("Real pages are more like four kilobytes, so a dense array walk misses only once per page: about one miss "
                 "for every thousand integers.",
                 FadeOut(out1), FadeOut(out2), FadeOut(lab32), strip.stamp(3, False), late(1.5, FadeIn(lab4k)))
        # S08.6
        strip2 = HitMissStrip(10, cell=0.32, indices=False)
        strip2.marks.align_to(strip.marks, LEFT)
        for i in range(10):
            strip2.marks[i].move_to(P3(strip.marks[i].get_x(), -1.2))
            strip2.letters[i].move_to(strip2.marks[i])
        self.solid(strip2)
        with self.narrate("And if the program runs the loop again soon after, every access hits. Ten out of ten. That is "
                          "temporal locality: something used recently will probably be used again soon."):
            self.play(FadeOut(lab4k), FadeIn(strip2), run_time=0.6)
            for i in range(10):
                pg = a_pos(g, i)[1]
                self.play(strip2.stamp(i, True, run_time=0.25), tlb.flash_row(WALK_ROWS[pg][0], HIT, run_time=0.25))
            self.wait(1.0)
            self.play(self.terms.note("temporal locality"))
        # S08.7
        self.say("Every cache bets on these two habits. Many programs have them, and then the hit rate is high.",
                 prof.change("explaining"), late(1.0, strip.pulse(True)), late(1.0, strip2.pulse(True)))
        # S08.8
        sp = VGroup(*[Square(0.28).set_fill(mix(GOLD, BG, 0.3), 1).set_stroke(GOLD, 1.5) for _ in range(3)]).arrange(RIGHT, buff=0.02)
        sp_l = label("space", 18, DIM).next_to(sp, DOWN, buff=0.1)
        tm = loop_arrow(0.25, color=GOLD)
        tm_l = label("time", 18, DIM).next_to(tm, DOWN, buff=0.1)
        icons = VGroup(VGroup(sp, sp_l), VGroup(tm, tm_l)).arrange(RIGHT, buff=1.2)
        card = TipCard(VGroup(), title="TIP: Use caching when possible", width=5.4, height=2.5, font_size=22)
        card.move_to(P3(2.8, 0.4))
        icons.move_to(card.content_center() + UP * 0.3)
        body = label("Fast caches must be small.", 22).move_to(card.content_center() + DOWN * 0.55)
        self.say("Then why not make the TLB huge, and keep every translation in it?",
                 stu.change("curious"), FadeOut(tlb), FadeOut(strip), FadeOut(strip2),
                 late(1.0, card.slide_in()), late(1.6, FadeIn(icons)))
        # S08.9
        self.say("Physics. A fast cache has to be small, close to the processor. A big one is a slow one, which defeats "
                 "the purpose.", prof.change("thinking"), late(1.0, Write(body)))
        # S08.10
        self.say("So we're stuck with small, fast caches, and the question is how to use them well.",
                 late(2.0, card.slide_out()), late(2.0, FadeOut(icons)), late(2.0, FadeOut(body)),
                 late(2.6, FadeOut(fig)), late(2.6, FadeOut(cells)))
