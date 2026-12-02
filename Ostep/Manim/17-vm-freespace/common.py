"""Episode 17 (Free-Space Management): constants, builders and the scene base."""
import sys
from pathlib import Path

_HERE = Path(__file__).resolve().parent
_ROOT = _HERE.parents[2]
for _p in (str(_ROOT), str(_HERE)):
    if _p not in sys.path:
        sys.path.insert(0, _p)

import numpy as np  # noqa: E402
from manim import *  # noqa: E402,F401,F403
from ostep_lib import *  # noqa: E402,F401,F403
from ostep_lib.props.p04_icons import *  # noqa: E402,F401,F403
from ostep_lib.props.p08_icons import medal_glyph, bookmark_glyph, Dial  # noqa: E402

CORAL, MINT, GOLD3 = PROCESS_COLORS[0], PROCESS_COLORS[1], PROCESS_COLORS[2]
GREEN_OK = "#8BE07A"
RED = "#E5534B"
BADGE_TEXT = "17 · Free-Space Management"
CRUX_Q = "How should free space be managed, when satisfying variable-sized requests?"
CRUX_SUB = ("What strategies can be used to minimize fragmentation? "
            "What are the time and space overheads of alternate approaches?")


def P3(x, y=0.0):
    return np.array([float(x), float(y), 0.0])


def label(text, size=24, color=TEXT, **kw):
    return Text(text, font_size=size, color=color, **kw)


def crux_card():
    return CruxCard(CRUX_Q, CRUX_SUB, accent=VIRT, width=10.0, question_size=30, subtitle_size=24)


def finish_strip(scene, card):
    scene.remove(*card.get_family())
    s = crux_card().strip()
    scene.add(s)
    scene.strip = s
    scene.wait(0.3)
    return s


def chip(text, color=None, font_size=20):
    """A mint request pill (mono text)."""
    color = color or MINT
    t = mono_text(text, font_size, BG)
    box = RoundedRectangle(width=t.width + 0.3, height=t.height + 0.2, corner_radius=0.14)
    box.set_fill(color, 1).set_stroke(outline_of(color), 2)
    g = VGroup(box, t.move_to(box))
    g.box, g.text = box, t
    return g


def retext_chip(c, text):
    new = chip(text, c.box.get_fill_color()).move_to(c.get_center())
    return Transform(c, new)


class Ep17Scene(NarratedScene):
    def setup(self):
        super().setup()
        self.terms = TermHighlight(accent=VIRT)

    def world(self, stu="neutral", prof="neutral", mode="corner", badge=True, strip=True):
        if badge:
            self.badge = SectionBadge(BADGE_TEXT, accent=VIRT)
            self.add(self.badge)
        if strip:
            self.strip = crux_card().strip()
            self.add(self.strip)
        self.stu, self.prof = host_pair(mode, stu, prof)
        self.add(self.stu, self.prof)
        return self.stu, self.prof

    def solid(self, *mobs):
        for m in mobs:
            self.allow_overlap(m, m, "parts of one prop touch by design")


# ---------------------------------------------------------------------------
# The 30-byte strip and its free list (S01, S05-S07)
# ---------------------------------------------------------------------------
def strip30():
    s = FsStrip30()
    s.used = s.used_block(10, 10, CORAL)
    return s


def region_label(s, a, b, text):
    return label(text, 20, TEXT if text != "used" else CORAL).move_to(s.label_point(a, b))


def region_labels(s):
    return VGroup(region_label(s, 0, 10, "free"), region_label(s, 10, 20, "used"), region_label(s, 20, 30, "free"))


def chain2(second=("addr 20", "len 10")):
    return FsFreeList([("addr 0", "len 10"), second], center=(0, -0.7, 0), spacing=2.1)


def ties_for(s, fl, spans):
    return VGroup(*[fs_tie(fl.node(i), s.hole_bottom(a, b)) for i, (a, b) in enumerate(spans)])


def build_s05_end():
    s = strip30()
    labs = region_labels(s)
    fl = chain2()
    ties = ties_for(s, fl, [(0, 10), (20, 30)])
    return s, labs, fl, ties


def mint_byte(s):
    return heap_block(s.row, 20, 1, MINT)


def ptr20(s):
    t = mono_text("ptr = 20", 20, MINT).move_to(P3(1.75, 2.1))
    tip = s.row.cell_center(20) + UP * (s.row.cw / 2 + 0.04)
    a = Arrow(t.get_right() + RIGHT * 0.05 + DOWN * 0.05, tip, buff=0.02, stroke_width=3, tip_length=0.13,
              max_tip_length_to_length_ratio=0.4).set_color(MINT)
    return VGroup(t, a)


def build_s06_end():
    s = strip30()
    labs = region_labels(s)
    labs[2].move_to(s.label_point(21, 30))
    fl = chain2(("addr 21", "len 9"))
    ties = ties_for(s, fl, [(0, 10), (21, 30)])
    return s, labs, fl, ties, mint_byte(s), ptr20(s)


# ---------------------------------------------------------------------------
# The chunk column (S09-S11): Figures 17.3-17.7
# ---------------------------------------------------------------------------
COL_X, COL_TOP, COL_BOT, COL_W = -0.6, 2.3, -2.0, 2.2
FH, HDR, BODY = 0.3, 0.6, 0.45
CHUNK = HDR + BODY            # 1.05
ANN_X = 1.35
PTR_X = -2.5


def column():
    return FsChunkColumn(COL_X, COL_TOP, COL_BOT, COL_W)


def header(col, off, f1, f2):
    h = FsHeaderSlab([f1, f2], width=COL_W, field_h=FH)
    return col.place_top(h, off)


def body(col, off, used=True):
    b = fs_body(COL_W, BODY, used=used)
    return col.place_top(b, off)


def used_chunk(col, i):
    off = i * CHUNK
    return header(col, off, "size: 100", "magic: 1234567"), body(col, off + HDR)


def ann(text, y):
    t = label(text, 18, DIM)
    return t.move_to(P3(ANN_X + t.width / 2, y))


def ptr_to(col, name, y):
    return fs_ptr(name, y, col.left_x() - 0.05, label_x=PTR_X)


def head_for(col, hdr):
    return ptr_to(col, "head", hdr.boxes[0].get_y())


def addr_tag():
    return ann("[virtual address: 16KB]", 2.15)


def build_s09_end():
    col = column()
    fh = header(col, 0, "size: 4088", "next: 0")
    return col, fh, head_for(col, fh), addr_tag()


def build_s10_end():
    col = column()
    chunks = [used_chunk(col, i) for i in range(3)]
    anns = VGroup(*[ann("100 bytes allocated", b.get_y()) for _, b in chunks])
    fh = header(col, 3 * CHUNK, "size: 3764", "next: 0")
    tail_ann = ann("free 3764-byte chunk", (fh.get_bottom()[1] + COL_BOT) / 2)
    return col, chunks, anns, fh, head_for(col, fh), tail_ann, addr_tag()


# ---------------------------------------------------------------------------
# Policy list (S13-S14)
# ---------------------------------------------------------------------------
def policy_list(vals=("10", "30", "20")):
    return FsFreeList(list(vals), center=(0, 0.5, 0), spacing=2.1, radius=0.42, font_size=24)


def search_tag():
    return label("search: whole list", 20, DIM).move_to(P3(0, -0.7))


def build_s13_end():
    pl = policy_list(("10", "15", "20"))
    c = chip("malloc(15)").move_to(P3(0, 1.75))
    tag = search_tag()
    xm = x_mark(0.3).next_to(tag, RIGHT, buff=0.25)
    return pl, c, tag, xm


# ---------------------------------------------------------------------------
# Recap (S19-S20)
# ---------------------------------------------------------------------------
RECAP = ("1. External fragmentation", "2. Free list: split, coalesce", "3. Headers; list inside free space",
         "4. Best / worst / first / next fit", "5. Segregated lists, slabs, buddies")
RECAP_Y = (1.5, 0.75, 0.0, -0.75, -1.5)


def recap_icons():
    def mini_strip():
        cells = VGroup(*[Square(0.14) for _ in range(9)]).arrange(RIGHT, buff=0)
        for i, c in enumerate(cells):
            c.set_stroke(MEM_COLOR, 1.5).set_fill(CORAL if 3 <= i < 6 else BG, 0.9 if 3 <= i < 6 else 1)
        return cells

    i1 = mini_strip()
    i2 = VGroup(FsListNode("10", radius=0.2, font_size=12), FsListNode("10", radius=0.2, font_size=12)).arrange(RIGHT, buff=0.12)
    i2.add(MathTex(r"\to", font_size=26).next_to(i2, RIGHT, buff=0.08), FsListNode("20", radius=0.2, font_size=12))
    i2[-1].next_to(i2[-2], RIGHT, buff=0.08)
    i3 = FsHeaderSlab(["size", "magic"], width=0.9, field_h=0.18, font_size=11)
    n = FsListNode("20", radius=0.22, font_size=12)
    i4 = VGroup(n, fs_scan_ring(0.3).move_to(n))
    i5 = VGroup(Rectangle(width=1.0, height=0.14), Rectangle(width=0.5, height=0.14), Rectangle(width=0.25, height=0.14))
    i5.arrange(DOWN, aligned_edge=LEFT, buff=0.06).set_stroke(MEM_COLOR, 2)
    icons = VGroup(i1, i2, i3, i4, i5)
    for ic, y in zip(icons, RECAP_Y):
        ic.move_to(P3(4.0, y))
    return icons


def build_recap():
    head = Text("Recap", font_size=34, color=VIRT).move_to(P3(-3.6, 2.2))
    lines = VGroup(*[Text(t, font_size=24) for t in RECAP])
    for l, y in zip(lines, RECAP_Y):
        l.move_to(P3(-4.8, y), aligned_edge=LEFT)
    return head, lines, recap_icons()


# ---------------------------------------------------------------------------
# S03-S04: interface code and the small heap row
# ---------------------------------------------------------------------------
def interface_code():
    cw = CodeWalker("void *malloc(size_t size);\nvoid free(void *ptr);", font_size=22)
    cw.move_to(P3(0, 1.75))
    bar = cw.add_bar(CPU_COLOR, line=1)
    return cw, bar


S03_X0, S03_Y = -2.31, 0.1


def heap_row_s03():
    row = HeapRow(n=12, cell=0.42, label="heap").place(S03_X0, S03_Y)
    blocks = [heap_block(row, 2, 3, CORAL), heap_block(row, 7, 2, CORAL)]
    return row, blocks
