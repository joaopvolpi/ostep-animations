import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403

USED12 = (1, 3, 4, 8, 9, 13, 14, 19, 22)
DROP = {"dir": 0, "p1": 11, "p2": 20}


def frame_grid():
    cells = VGroup(*[Square(0.6).set_fill(BG, 1).set_stroke(MEM_COLOR, 2) for _ in range(24)]).arrange_in_grid(4, 6, buff=0)
    cells.move_to(P3(2.6, 0.5))
    for k in USED12:
        cells[k].set_fill(GREY, 1)
    return cells


class S12Gains(Ep20Scene):
    def construct(self):
        stu, prof = self.world("excited", "proud")
        d, p1, p2, ar, na = tree10()
        self.solid(d, p1, p2)
        self.add(d, p1, p2, ar, na)
        tree = VGroup(d, p1, p2, ar)
        tree_t = tree.copy().scale(0.6).move_to(P3(-3.4, 0.75))
        grid = frame_grid()
        glab = label("physical memory", 18, DIM).next_to(grid, UP, buff=0.1)
        # S12.1
        self.say("Multi-level page tables have two clear advantages.",
                 FadeOut(na), Transform(tree, tree_t, run_time=1.0), late(0.8, FadeIn(VGroup(grid, glab))))
        # S12.2
        def bar_row(name, n, y):
            sq = VGroup(*[Square(0.22).set_fill(MEM_COLOR, 0.8).set_stroke(TEXT, 1) for _ in range(n)]).arrange(RIGHT, buff=0.06)
            t = label(name, 18, DIM)
            g = VGroup(t, sq).arrange(RIGHT, buff=0.2)
            g.move_to(P3(-3.4, y))
            g.sq = sq
            return g
        r1 = bar_row("linear:", 4, -1.35)
        r2 = bar_row("multi-level:", 3, -1.75)
        r1.align_to(r2, LEFT)
        self.say("First, the table only takes space in proportion to the address space you're actually using. A sparse address space gets a compact table.",
                 late(1.5, FadeIn(r1)), late(2.5, FadeIn(r2)), late(5.0, Indicate(r2.sq, color=GREEN_OK)))
        # S12.3
        tiles = VGroup()
        cols = {"dir": DIR_COLOR, "p1": PTI_COLOR, "p2": PTI_COLOR}
        srcs = {"dir": d, "p1": p1, "p2": p2}
        moves = []
        for key, k in DROP.items():
            tile = Square(0.5).set_fill(mix(cols[key], BG, 0.5), 1).set_stroke(cols[key], 3).move_to(srcs[key].get_center())
            tiles.add(tile)
            moves.append(Succession(FadeIn(tile, run_time=0.3), tile.animate(run_time=0.9).move_to(grid[k])))
        self.say("Second, every piece of the table fits neatly inside one page. When the table needs to grow, the OS grabs the next free page.",
                 late(1.5, LaggedStart(*moves, lag_ratio=0.4, run_time=2.4)))
        # S12.4
        slab = Rectangle(width=3.6, height=0.5).set_fill(mix(CORAL, BG, 0.4), 1).set_stroke(CORAL, 3)
        slab_t = label("4 MB", 20, TEXT).move_to(slab)
        slab_g = VGroup(slab, slab_t).move_to(grid.get_top() + UP * 0.9)
        self.allow_overlap(slab_g, None, "the contiguous slab tries to land and bounces")
        with self.narrate("Compare that with a linear table, which must sit in physical memory as one contiguous block: finding four free megabytes in a row can be a real challenge."):
            self.wait(2.5)
            self.play(FadeIn(slab_g), run_time=0.4)
            self.play(slab_g.animate.shift(DOWN * 0.6), run_time=0.5)
            self.play(Indicate(slab, color=RED, scale_factor=1.05), slab_g.animate.shift(UP * 0.3), run_time=0.5)
            self.play(FadeOut(slab_g), run_time=0.4)
        # S12.5
        garr = VGroup(*[CurvedArrow(tiles[0].get_center(), tiles[k].get_center(), angle=-PI / 3, tip_length=0.15).set_color(TEXT)
                        for k in (1, 2)])
        self.say("The directory adds a level of indirection: it points to the pieces, so the pieces can live anywhere in physical memory.",
                 late(0.8, self.terms.note("level of indirection")), late(1.5, LaggedStart(*[Create(a) for a in garr], lag_ratio=0.4)))
        # S12.6
        self.play(FadeOut(VGroup(tree, grid, glab, r1, r2, tiles, garr)), run_time=0.6)
        self.beat(0.2)
