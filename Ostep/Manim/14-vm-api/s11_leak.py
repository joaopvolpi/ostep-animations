import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403

SRC = "while (1) {\n    char *p = malloc(1024);\n}"
COMP_AT = P3(3.4, -1.0)


def computer():
    return Computer("idle").scale(0.45).move_to(COMP_AT)


def build_s11_end(desk):
    ch = chip(4, "forgot to free")
    cw = code(SRC, font_size=16)
    p = box_at(desk, 0, "p", GOLD)
    live = heap_block(desk.heap, 10, 2, GOLD)
    ar = arrow(p, live)
    return ch, cw, p, live, ar, computer()


class S11Leak(Ep14Scene):
    def construct(self):
        stu, prof = self.world("confused", "explaining")
        d = self.desk
        ch = chip(3, "uninitialized read")
        self.add(ch)
        # S11.1
        with self.narrate("Fourth: forgetting to free. That's a memory leak."):
            self.play(ch.swap_to(4, "forgot to free"), run_time=0.6)
            self.play(self.terms.show("memory leak"))
        # S11.2
        cw = code(SRC, font_size=16)
        p = box_at(d, 0, "p", GOLD)
        comp = computer()
        blocks = [heap_block(d.heap, 2 * k, 2, GOLD) for k in range(6)]
        self.own(p, *blocks)
        with self.narrate("For a long-running program, like a web server, slow leaking eventually uses everything up. "
                          "Then it must be restarted."):
            self.play(FadeIn(cw), FadeIn(p), FadeIn(comp), run_time=0.6)
            ar = None
            for k, b in enumerate(blocks):
                new = arrow(p, b)
                self.own(new)
                anims = [FadeIn(b, scale=0.7)]
                if ar is None:
                    anims.append(GrowArrow(new))
                else:
                    anims += [ReplacementTransform(ar, new), blocks[k - 1].grey()]
                self.play(*anims, run_time=0.55)
                ar = new
            self.play(comp.change("overwhelmed"), Indicate(d.heap, color=RED, scale_factor=1.0), run_time=0.8)
        # S11.3
        self.say("But what about languages with a garbage collector? Don't they take care of this?", stu.change("curious"))
        # S11.4
        self.say("Many newer languages do support automatic memory management: you ask for an object with something like new, "
                 "but never free it.", prof.change("explaining"))
        # S11.5
        gc = GarbageCollector()
        self.own(gc)
        self.say("A garbage collector runs, finds what has no references left, and frees it.",
                 late(0.8, self.terms.note("garbage collector")), late(0.5, gc.sweep(d.heap, blocks[:5], run_time=2.4)),
                 late(3.0, comp.change("idle")))
        self.play(FadeOut(gc), run_time=0.3)
        # S11.6
        self.say("But note: if you still hold a reference to something, no collector will ever free it. "
                 "So leaks remain a problem even in modern languages.",
                 late(1.0, Indicate(VGroup(blocks[5], ar), color=CPU_COLOR, scale_factor=1.0)))
