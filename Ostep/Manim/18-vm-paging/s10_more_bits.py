import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403


class S10MoreBits(Ep18Scene):
    def hit(self, t, row, col, value, label_text, color=YELLOW):
        chip = AddressChip(label_text, color=CORAL, font_size=16)
        cell = t.cell(row, col)
        self.allow_overlap(chip, t, "the access chip reaches its row")
        start = P3(t.header_band.get_left()[0] - 0.9, cell.get_center()[1])
        chip.move_to(start)
        self.play(FadeIn(chip, scale=0.6), run_time=0.3)
        self.play(chip.animate.move_to(t.row_bgs[row].get_left() + RIGHT * 0.1), run_time=0.5)
        self.play(FadeOut(chip), t.set_bit(row, col, value, flash=color), run_time=0.5)

    def construct(self):
        stu, prof = self.world("excited", "proud")
        a8 = as8(invalid=True)
        t = table8(invalid=True, prot=True)
        self.solid(a8, t)
        self.add(a8, t)
        # S10.1
        vals = pda_values()
        with self.narrate("A few more bits matter later, so let's just name them."):
            self.play(FadeOut(a8), t.animate.shift(T10_AT - T8_AT), prof.change("explaining"), run_time=0.8)
            self.play(t.add_columns(["P", "D", "A"], vals), run_time=0.9)
        # S10.2
        disk = Disk(width=1.1, height=0.9).move_to(P3(3.0, 0.3))
        dcap = label("swapped out", 16, DIM).move_to(P3(3.0, -0.6))
        self.solid(disk)
        r7 = t.row_index(7)
        tile = Rectangle(width=0.5, height=0.3).set_fill(CORAL, 0.9).set_stroke(outline_of(CORAL), 1.5)
        tile.move_to(t.row_bgs[r7].get_right() + RIGHT * 0.35)
        with self.narrate("The present bit says whether the page is in physical memory or out on disk: swapped out."):
            self.play(self.terms.note("present bit"), run_time=0.8)
            self.wait(1.0)
            self.play(FadeIn(disk), FadeIn(dcap), t.set_bit(r7, "P", 0, flash=MEM_COLOR), FadeIn(tile), run_time=0.8)
            self.play(tile.animate.scale(0.7).move_to(disk.get_center()), run_time=0.9)
        # S10.3
        tag = ep_tag("→ Ep. 21").next_to(dcap, DOWN, buff=0.15)
        self.say("Swapping lets the OS free memory by moving rarely used pages to disk; that's coming in a few episodes.",
                 late(3.0, FadeIn(tag)))
        # S10.4
        with self.narrate("The dirty bit says whether the page was modified since it came into memory."):
            self.play(FadeOut(VGroup(disk, dcap, tile, tag)), t.set_bit(r7, "P", 1, flash=MEM_COLOR), run_time=0.6)
            self.play(self.terms.note("dirty bit"), run_time=0.8)
            self.hit(t, 1, "D", 1, "store")
        # S10.5
        with self.narrate("And the reference bit, also called the accessed bit, says whether it was accessed recently, which "
                          "helps pick which pages to keep in memory, a topic called page replacement."):
            self.wait(1.4)
            self.play(self.terms.note("reference bit"), run_time=0.8)
            self.hit(t, 0, "A", 1, "load")
            self.hit(t, t.row_index(6), "A", 1, "load")
            self.play(t.set_bit(1, "A", 1), stu.change("curious"), run_time=0.6)
