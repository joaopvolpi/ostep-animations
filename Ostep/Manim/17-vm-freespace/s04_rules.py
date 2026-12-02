import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403


class S04Rules(Ep17Scene):
    def construct(self):
        stu, prof = self.world("confused", "explaining")
        cw, bar = interface_code()
        bar.set_y(cw.line_mob(2).get_y())
        row, blocks = heap_row_s03()
        b1, b2 = blocks
        self.add(cw, bar, row, b1, b2)
        self.solid(VGroup(row, b1, b2))
        under_y = S03_Y - 0.65
        # S04.1
        self.say("You said fragmentation. The one inside the slot, from episode fifteen?",
                 FadeOut(cw.everything()), stu.change("curious"))
        # S04.2
        extra = hatch_rect(row.cw - 0.09, row.cw - 0.09, color=TEXT, spacing=0.1, stroke_width=1.2, fill=CORAL,
                           fill_opacity=0.35).move_to(row.cell_center(4))
        self.allow_overlap(extra, VGroup(row, b1), "waste drawn inside the chunk")
        l1 = label("asked 3, got 4", 18, DIM).move_to(P3(row.cell_center(3)[0], under_y))
        self.say("That's the other kind. If the library hands out more than was asked for, the extra is wasted inside the "
                 "chunk: internal fragmentation.", prof.change("explaining"), late(1.5, FadeIn(extra)), late(3.0, FadeIn(l1)))
        # S04.3
        holes = [(0, 2), (5, 7), (9, 12)]
        glows = VGroup(*[SurroundingRectangle(VGroup(*row.cells[a:b]), color=KERNEL_COLOR, buff=0.02, stroke_width=3)
                         for a, b in holes])
        l2 = label("holes between chunks", 18, DIM).move_to(P3(row.cell_center(6)[0] - row.cw / 2, under_y))
        self.allow_overlap(glows, row, "highlight frames on the holes")
        with self.narrate("It happens, but today we mostly care about the external kind, the holes between chunks."):
            self.play(FadeOut(l1), FadeOut(extra), run_time=0.5)
            self.play(Create(glows), FadeIn(l2), run_time=0.8)
            self.wait(1.0)
            self.play(FadeOut(glows), run_time=0.5)
        # S04.4
        p = var_box("p", CORAL).move_to(P3(row.cell_center(3)[0], -1.35))
        arr = pointer_arrow(p, b1.bottom_point(1), CORAL)
        lock1 = Padlock(size=0.38).move_to(P3(-0.6, -1.35))
        with self.narrate("Two more rules. Once a chunk is handed out, it can't move. The program holds a pointer to it, so the "
                          "library can't slide chunks together to close the holes."):
            self.play(FadeOut(l2), FadeIn(p), GrowArrow(arr), run_time=0.8)
            self.wait(1.6)
            self.play(b1.animate.shift(LEFT * 0.3), run_time=0.5)
            self.play(FadeIn(lock1, scale=1.2), run_time=0.4)
            self.play(lock1.shake() if hasattr(lock1, "shake") else Wiggle(lock1), b1.animate.shift(RIGHT * 0.3), run_time=0.6)
        # S04.5
        self.say("That trick, compaction, is off the table.", self.terms.note("compaction"))
        # S04.6
        right = row.boundary_x(12)
        wall = Line(P3(right, S03_Y - 0.35), P3(right, S03_Y + 0.35)).set_stroke(CPU_COLOR, 6)
        lock2 = Padlock(size=0.38).move_to(P3(right + 0.5, S03_Y))
        self.say("And the heap is one region of fixed size. Real libraries can ask the OS for more, and we'll see how later.",
                 Create(wall), late(0.5, FadeIn(lock2)), late(1.5, FadeOut(VGroup(p, arr, lock1))))
        # S04.7
        self.play(FadeOut(VGroup(row, b1, b2, wall, lock2)), run_time=0.5)
        self.wait(0.2)
