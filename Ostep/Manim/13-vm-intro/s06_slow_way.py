import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403


def block(color):
    return Square(0.32).set_fill(color, 1).set_stroke(outline_of(color), 2)


class S06SlowWay(Ep13Scene):
    def fly(self, cells, color, to_disk, run_each=0.35):
        """Blocks fly between memory cells and the disk, one play each (no Succession flashes)."""
        for c in cells:
            b = block(color)
            i = self.m.cells.submobjects.index(c)
            if to_disk:
                b.move_to(c)
                path = ArcBetweenPoints(c.get_center(), self.disk.top_point(), angle=-0.8)
                self.add(b)
                self.play(MoveAlongPath(b, path), self.m.clear_cell(i, run_time=run_each * 0.5),
                          self.disk.spin(1 / 3, run_time=run_each), run_time=run_each)
            else:
                b.move_to(self.disk.top_point())
                path = ArcBetweenPoints(self.disk.top_point(), c.get_center(), angle=0.8)
                self.add(b)
                self.play(MoveAlongPath(b, path), self.disk.spin(1 / 3, run_time=run_each), run_time=run_each)
                c.set_fill(color, 0.6)
            self.remove(b)

    def construct(self):
        stu, prof = self.world("curious", "explaining")
        desks = build_s05_end()
        self.add(desks)
        m, cpu, d = mem6(), cpu6(), disk6()
        self.m, self.disk = m, d
        self.solid(m)
        for c in m.cells:
            c.set_fill(COL["A"], 0.6)
        a = proc("A", "running", 0.5)
        feet_to(a, cpu.slot_point())
        # S06.1
        self.say("Memory. A program expects all of memory to itself.", FadeOut(desks), prof.change("explaining"),
                 late(0.5, AnimationGroup(FadeIn(m), FadeIn(cpu), FadeIn(a), FadeIn(d))))
        # S06.2
        with self.narrate("So here is the naive way: stop A, copy everything in memory out to the disk,"):
            self.play(FadeOut(a), run_time=0.4)
            self.fly(list(m.cells), COL["A"], True)
        # S06.3
        b = proc("B", "running", 0.5)
        feet_to(b, cpu.slot_point())
        with self.narrate("load B from the disk, run B for a while, and so on."):
            self.fly(list(m.cells), COL["B"], False)
            self.play(FadeIn(b), run_time=0.4)
        # S06.4
        slot = save_slot(0.6).move_to(P3(0.4, -0.6))
        tk = tick_mark(0.25, GREEN_OK, 5).next_to(slot, RIGHT, buff=0.1)
        self.say("Saving the registers is quick: a few numbers.", FadeIn(slot), late(0.6, GrowFromCenter(tk)))
        # S06.5
        slow = [m.cells[5], m.cells[4], m.cells[3]]
        with self.narrate("But saving all of memory to disk is brutally slow, and the bigger memory grows, the worse it gets."):
            self.play(FadeOut(slot), FadeOut(tk), run_time=0.5)
            self.fly(slow, COL["B"], True, run_each=1.6)
        # S06.6
        clk = idle_clock(cpu)
        with self.narrate("The CPU sits idle while the disk grinds."):
            self.play(b.change("blocked"), FadeIn(clk), run_time=0.5)
            self.play(VGroup(cpu, b).animate.set_opacity(0.35), clk.spin(1, run_time=0.8), run_time=0.8)
            self.play(clk.spin(1, run_time=1.0), run_time=1.0)
        # S06.7
        self.say("That's awful. Just leave them there!", stu.says("Just leave them there!", expression="frustrated"))
