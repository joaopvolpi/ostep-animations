"""Preview of episode 17's props: python -m manim -ql -s ostep_lib/props/p17_preview.py P17PropSheet"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from manim import *  # noqa: E402
from ostep_lib import *  # noqa: E402,F401,F403


class P17PropSheet(Scene):
    def construct(self):
        apply_style(self)
        strip = FsStrip30(y=3.0)
        used = strip.used_block(10, 10, PROCESS_COLORS[0])
        fl = FsFreeList([("addr 0", "len 10"), ("addr 20", "len 10")], center=(0, 1.5, 0))
        ties = VGroup(fs_tie(fl.node(0), strip.hole_bottom(0, 10)), fs_tie(fl.node(1), strip.hole_bottom(20, 30)))
        self.add(strip, used, fl, ties)
        pol = FsFreeList(["10", "30", "20"], center=(-3.0, 0.0, 0), spacing=1.5, radius=0.42, font_size=24)
        pol.scale(0.8)
        ring = fs_scan_ring(0.45).move_to(pol.node(1))
        self.add(pol, ring)
        col = FsChunkColumn(x=3.4, top=0.6, bottom=-3.6, width=2.2)
        h1 = FsHeaderSlab(["size: 100", "magic: 1234567"])
        col.place_top(h1, 0)
        b1 = fs_body()
        col.place_top(b1, 0.6)
        h2 = FsHeaderSlab(["size: 3980", "next: 0"])
        col.place_top(h2, 1.05)
        head = fs_ptr("head", h2.get_top()[1] - 0.15, col.left_x() - 0.05)
        el = fs_elbow(h1.boxes[1].get_y(), h2.boxes[0].get_y(), col.right_x() + 0.3, col.right_x())
        self.add(col, h1, b1, h2, head, el)
        bars = VGroup(BuddyBar(4, "64KB"), BuddyBar(2, "32KB"), BuddyBar(1, "16KB"), BuddyBar(0.5, "8KB"))
        bars.arrange(DOWN, aligned_edge=LEFT, buff=0.2).move_to((-3.6, -2.4, 0))
        ov = bars[3].used_overlay(7 / 8)
        self.add(bars, ov)
        cache = FsCacheRow(5, "lock cache").move_to((0.2, -1.6, 0))
        slab = fs_slab_strip().move_to((0.2, -2.8, 0))
        self.add(cache, cache.object_in(1), slab)
