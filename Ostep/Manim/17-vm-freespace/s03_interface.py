import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403


class S03Interface(Ep17Scene):
    def construct(self):
        stu, prof = self.world("curious", "explaining")
        # S03.1
        self.say("Before we build anything, let's fix the rules of the game. We'll play the role of a user-level malloc library.")
        # S03.2
        cw, bar = interface_code()
        with self.narrate("The interface is the one from episode fourteen. malloc takes a size, the number of bytes the program "
                          "wants, and returns a pointer to a region at least that big."):
            self.play(cw.write_in(run_time=1.4))
            self.play(FadeIn(bar), run_time=0.4)
            self.wait(1.4)
            self.play(cw.indicate(1), run_time=1.0)
            self.wait(1.2)
            self.play(cw.circumscribe(1), run_time=1.0)
        # S03.3
        q = label("size?", 22, CPU_COLOR).next_to(cw.code.background, RIGHT, buff=0.25).set_y(cw.line_mob(2).get_y())
        with self.narrate("free takes the pointer, and nothing else. Notice that: the program never tells the library how big "
                          "the chunk was. The library has to figure that out by itself."):
            self.play(cw.move_bar(0, 2), run_time=0.5)
            self.wait(0.6)
            self.play(cw.indicate(2), run_time=0.9)
            self.play(FadeIn(q, scale=1.3), stu.change("confused"), run_time=0.6)
        # S03.4
        row, blocks = heap_row_s03()
        self.solid(VGroup(row, *blocks))
        self.say("The region the library manages is the heap.", Create(row), late(0.8, FadeIn(VGroup(*blocks))))
        # S03.5
        mini = FsFreeList([("0", "2"), ("5", "2"), ("9", "3")], center=(0, -1.25, 0), spacing=1.5, radius=0.3,
                          font_size=14, label_size=16)
        ties = VGroup(*[fs_tie(mini.node(i), (row.cell_center(a) + row.cell_center(b - 1)) / 2 + DOWN * row.cw / 2)
                        for i, (a, b) in enumerate(((0, 2), (5, 7), (9, 12)))])
        self.solid(mini)
        self.say("And to remember which parts of it are free, it keeps a data structure called the free list. It doesn't have "
                 "to be a list, really. Any structure that tracks the free chunks will do.",
                 FadeOut(q), late(1.0, FadeIn(mini)), late(1.6, Create(ties)))
        # S03.6
        self.play(FadeOut(VGroup(mini, ties)), run_time=0.5)
        self.wait(0.2)
