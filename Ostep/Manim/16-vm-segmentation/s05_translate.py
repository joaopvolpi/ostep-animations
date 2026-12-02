import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403


def feed(scene, t, m, r):
    """Animation list: the row's Size/Base values fly into the MMU's bounds/base cells."""
    cs = t.value(r, "Size").copy()
    cb = t.value(r, "Base").copy()
    scene.mover(cs, cb)
    scene.add(cs, cb)
    scene.play(cs.animate.move_to(m.bounds_cell), cb.animate.move_to(m.base_cell), run_time=0.7)
    scene.play(m.set_bounds(VALS_A[r - 1][1]), m.set_base(VALS_A[r - 1][0]), FadeOut(cs), FadeOut(cb), run_time=0.4)


class S05Translate(Ep16Scene):
    def construct(self):
        stu, prof = self.world("curious", "explaining")
        v, p = vseg(), phys()
        cpu, pr = cpu_a()
        m = mmu()
        t = table(1)
        self.add(v, p, cpu, pr, m, t)
        self.solid(v, p, m, t)
        start = chip_start(cpu)
        # S05.1
        mk = vmark(v, "code", "100", frac=0.15)
        self.say("Let's translate. The program fetches an instruction at virtual address one hundred. "
                 "That's in the code segment, which starts at virtual zero.",
                 late(1.6, FadeIn(mk, shift=LEFT * 0.1)), late(4.0, t.highlight_row(1)))
        # S05.2
        c1 = AddressChip("100")
        w1 = work("offset = 100 − 0 = 100")
        self.mover(c1)
        with self.narrate("So the offset into the segment is just one hundred. Check: one hundred is less than two kilobytes, fine. "
                          "Add the code base, thirty-two kilobytes: thirty-two thousand eight hundred sixty-eight. "
                          "That's the physical address the memory sees."):
            self.play(FadeIn(w1), run_time=0.5)
            feed(self, t, m, 1)
            self.wait(0.8)
            self.play(m.translate(c1, start, p.point_in("code", 0.35), "32868", run_time=4.5))
            self.wait(1.0)
        # S05.3
        mk2 = vmark(v, "heap", "4200", frac=0.1)
        with self.narrate("Easy. Same thing for the heap. Address 4200 plus the heap base."):
            self.play(stu.change("excited"), FadeOut(VGroup(c1, mk, w1)), t.unhighlight(), run_time=0.6)
            self.play(t.highlight_row(2), FadeIn(mk2, shift=LEFT * 0.1), run_time=0.5)
            feed(self, t, m, 2)
        # S05.4
        self.say("Try it.", prof.change("thinking"), min_time=1.0)
        # S05.5 naive: skip the comparator
        c2 = AddressChip("4200")
        self.mover(c2)
        c2.move_to(start)
        bad = p.point_in("free", 0.2, nth=2)
        xm = x_mark(0.3)
        xm.next_to(P3(p.region("free", 2).get_right()[0], bad[1]), RIGHT, buff=0.1)
        with self.narrate("4200 plus thirty-four kilobytes is 39,016. And that's wrong: it's past the end of the heap block, "
                          "in memory that isn't ours."):
            self.play(FadeIn(c2, scale=0.6), run_time=0.3)
            self.play(c2.animate(path_arc=-0.9).move_to(m.add_point()), run_time=0.8)
            self.play(m.flash("add", CPU_COLOR), c2.retext("39016", "physical"), run_time=0.4)
            self.play(c2.animate.move_to(m.exit_point()), run_time=0.3)
            self.play(c2.animate.move_to(bad), run_time=0.6)
            self.play(c2[0].animate.set_fill(RED), FadeIn(xm, scale=0.6), run_time=0.4)
        # S05.6
        self.say("Why didn't it work?", stu.change("confused"), min_time=1.2)
        # S05.7
        w2 = work("offset = 4200 − 4096 = 104")
        with self.narrate("Because the heap doesn't start at virtual zero. It starts at four kilobytes, 4096. What we need first is the "
                          "offset into the heap: which byte inside the segment the address refers to. 4200 minus 4096 is 104."):
            self.play(FadeOut(c2), FadeOut(xm), run_time=0.4)
            self.wait(1.2)
            self.play(Indicate(v.addr[4], color=CPU_COLOR, scale_factor=1.3), run_time=0.8)
            self.wait(2.0)
            self.play(self.terms.note("offset"))
            self.wait(1.5)
            self.play(Write(w2), run_time=1.0)
        # S05.8
        c3 = AddressChip("104")
        tk = tick_mark(0.3)
        self.mover(c3)
        good = p.point_in("heap", 0.3)
        tk.next_to(P3(p.region("heap").get_right()[0], good[1]), RIGHT, buff=0.1)
        with self.narrate("Now add the base: 104 plus thirty-four kilobytes is 34,920. Right inside the heap."):
            self.play(m.translate(c3, start, good, "34920", run_time=3.5))
            self.play(FadeIn(tk, scale=0.6), run_time=0.3)
        # S05.9
        with self.narrate("The base is added to the offset, never to the raw virtual address. For the code it didn't matter, "
                          "because the code starts at zero."):
            self.play(prof.change("explaining"), run_time=0.6)
            self.wait(4.0)
            self.play(FadeOut(VGroup(c3, tk, w2, mk2)), t.unhighlight(), run_time=0.6)
