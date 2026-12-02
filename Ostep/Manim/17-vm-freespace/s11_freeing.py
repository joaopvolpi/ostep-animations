import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403


class S11Freeing(Ep17Scene):
    def construct(self):
        stu, prof = self.world("curious", "explaining")
        col, chunks, anns, fh, hd, tail, tag = build_s10_end()
        self.add(col, *[m for c in chunks for m in c], *anns, fh, hd, tail, tag)
        self.solid(col)
        self.allow_overlap(VGroup(col, fh, *[m for c in chunks for m in c]), None, "chunks live inside the heap column")
        (h1, b1), (h2, b2), (h3, b3) = chunks
        edge = col.right_x()

        def free_body(b):
            nb = fs_body(COL_W, BODY, used=False).move_to(b)
            self.allow_overlap(nb, None, "free body inside the column")
            return nb

        def move_head(target_hdr):
            return hd.animate.shift(UP * (target_hdr.boxes[0].get_y() - hd.text.get_y()))

        # S11.1
        c = chip("free(16500)").move_to(P3(-4.7, -0.3))
        sptr = ptr_to(col, "sptr", b2.get_top()[1] - 0.05)
        self.say("Now the program returns the middle chunk: free of 16500.", FadeIn(c), late(1.2, FadeIn(sptr)))
        # S11.2
        parts = ["16384", "+ 108", "+ 8", "= 16500"]
        sm = VGroup(*[mono_text(t, 18) for t in parts]).arrange(RIGHT, buff=0.12)
        sm.move_to(P3(-3.15 - sm.width / 2, -0.9))
        self.say("That's the start of the heap, 16384, plus the first chunk's 108 bytes, plus this chunk's own eight-byte "
                 "header.", late(0.8, FadeIn(sm[0])), late(2.8, FadeIn(sm[1])), late(4.6, FadeIn(sm[2])), late(5.6, FadeIn(sm[3])))
        # S11.3
        nb2 = free_body(b2)
        e1 = fs_elbow(h2.boxes[1].get_y(), fh.boxes[0].get_y(), edge + 0.2, edge)
        nf2 = ann("(now free)", b2.get_y())
        with self.narrate("The library reads the header, sees a hundred bytes, and inserts the chunk at the head of the free "
                          "list. Its next points to the big chunk."):
            self.play(FadeOut(VGroup(c, sm, sptr)), run_time=0.5)
            self.play(Indicate(h2.texts[0], color=CPU_COLOR), run_time=0.7)
            self.play(FadeTransform(b2, nb2), h2.retext(1, "next: 16708"), ReplacementTransform(anns[1], nf2), run_time=0.8)
            self.play(Create(e1), run_time=0.8)
            self.play(move_head(h2), run_time=0.7)
        # S11.4
        self.say("Our list finally has two entries. And yes, the free space is fragmented. Unfortunate, but common.",
                 prof.change("worried"), late(0.8, Indicate(h2, color=MEM_COLOR, scale_factor=1.03)),
                 late(1.8, Indicate(fh, color=MEM_COLOR, scale_factor=1.03)))
        # S11.5
        nb1, nb3 = free_body(b1), free_body(b3)
        e2 = fs_elbow(h1.boxes[1].get_y(), h2.boxes[0].get_y(), edge + 0.4, edge)
        e3 = fs_elbow(h3.boxes[1].get_y(), h1.boxes[0].get_y(), edge + 0.6, edge)
        nf1, nf3 = ann("(now free)", b1.get_y()), ann("(now free)", b3.get_y())
        with self.narrate("Now the last two chunks are freed as well. Without coalescing, here's the result: four free chunks, a "
                          "hundred, a hundred, a hundred, and the big one, linked in a scrambled order."):
            self.play(FadeTransform(b1, nb1), h1.retext(1, "next: 16492"), ReplacementTransform(anns[0], nf1), run_time=0.8)
            self.play(Create(e2), run_time=0.6)
            self.play(FadeTransform(b3, nb3), h3.retext(1, "next: 16384"), ReplacementTransform(anns[2], nf3), run_time=0.8)
            self.play(Create(e3), run_time=0.7)
            self.play(move_head(h3), run_time=0.6)
        # S11.6
        with self.narrate("Everything's free, and it looks like a mess."):
            self.play(stu.change("surprised"), run_time=0.5)
            for e in (e3, e2, e1):
                self.play(Indicate(e, color=CPU_COLOR, scale_factor=1.0), run_time=0.45)
        # S11.7
        whole = header(col, 0, "size: 4088", "next: 0")
        self.allow_overlap(whole, None, "merged node inside the column")
        with self.narrate("Because we forgot to coalesce. Go through the list, merge the neighbours, and the heap is whole again."):
            self.play(prof.change("explaining"), run_time=0.5)
            self.wait(1.4)
            self.play(Uncreate(VGroup(e1, e2, e3)), run_time=0.6)
            self.play(FadeOut(VGroup(h1, nb1, h2, nb2, h3, nb3, fh, nf1, nf2, nf3, tail)), FadeIn(whole),
                      move_head(whole), run_time=1.0)
        # S11.8
        self.wait(0.5)
        self.play(FadeOut(VGroup(col, whole, hd, tag)), run_time=0.6)
