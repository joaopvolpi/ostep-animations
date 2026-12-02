import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403

BOUND_Y = -1.3


def boundary():
    return UserKernelBoundary(y=BOUND_Y, x_range=(-3.7, 4.4), top=BOUND_Y + 0.6, bottom=BOUND_Y - 0.6, label_x=-3.6,
                              user_opacity=0.0, kernel_opacity=0.0, label_size=18)


def os_box():
    r = RoundedRectangle(width=1.4, height=0.5, corner_radius=0.1).set_fill(KERNEL_COLOR, 0.9).set_stroke(outline_of(KERNEL_COLOR), 2)
    return VGroup(r, label("OS", 20, WHITE).move_to(r)).move_to(P3(0.6, -2.0))


def library_box(desk):
    r = DashedVMobject(SurroundingRectangle(desk.heap.cells, buff=0.12, corner_radius=0.1), num_dashes=40).set_stroke(CPU_COLOR, 2)
    t = label("malloc / free (library)", 18, CPU_COLOR).next_to(desk.heap.cells, DOWN, buff=0.25)
    return VGroup(r, t)


def anon_strip():
    cells = VGroup(*[Square(0.42).set_fill(LILAC, 0.6).set_stroke(outline_of(LILAC), 2) for _ in range(4)]).arrange(RIGHT, buff=0)
    cells.move_to(P3(-1.9, -0.25))
    t = label("mmap(): anonymous", 18, LILAC).next_to(cells, DOWN, buff=0.1)
    return cells, t


def build_s15_end(desk):
    bd, ob, lib = boundary(), os_box(), library_box(desk)
    blocks = VGroup(heap_block(desk.heap, 0, 2, CORAL), heap_block(desk.heap, 2, 2, MINT), heap_block(desk.heap, 4, 2, GOLD),
                    heap_block(desk.heap, 7, 2, MINT))
    brk = BreakMarker(desk.heap, 9, label_side=UP)
    cells, t = anon_strip()
    return bd, ob, lib, blocks, brk, cells, t


class S15BrkMmap(Ep14Scene):
    def construct(self):
        stu, prof = self.world("excited", "happy")
        d = self.desk
        sp = VGroup(d.stack, d.stack_wedge)
        bd, ob = boundary(), os_box()
        # S15.1
        self.say("You might have noticed we never mentioned system calls.", FadeOut(sp), late(0.5, bd.draw()), late(1.0, FadeIn(ob)))
        # S15.2
        lib = library_box(d)
        blocks = VGroup(heap_block(d.heap, 0, 2, CORAL), heap_block(d.heap, 2, 2, MINT), heap_block(d.heap, 4, 2, GOLD))
        self.own(lib, blocks)
        self.say("That's because malloc() and free() aren't system calls. They're library calls.",
                 late(1.0, FadeIn(lib)), late(2.0, LaggedStart(*[FadeIn(b, scale=0.7) for b in blocks], lag_ratio=0.3)))
        # S15.3
        top = lib[1].get_bottom() + DOWN * 0.05
        req = Arrow(top + LEFT * 0.2, ob.get_top() + LEFT * 0.2, buff=0.05, stroke_width=4, tip_length=0.15).set_color(CPU_COLOR)
        rep = Arrow(ob.get_top() + RIGHT * 0.2, top + RIGHT * 0.2, buff=0.05, stroke_width=4, tip_length=0.15).set_color(KERNEL_COLOR)
        self.own(req, rep)
        self.say("The library manages space inside your virtual address space, but it is itself built on system calls that ask the "
                 "OS for more memory, or hand some back.",
                 late(3.5, Succession(GrowArrow(req, run_time=0.6), bd.flash_at(req.get_x()))),
                 late(5.0, Succession(GrowArrow(rep, run_time=0.6), bd.flash_at(rep.get_x()))),
                 late(7.0, FadeOut(VGroup(req, rep))))
        # S15.4
        brk = BreakMarker(d.heap, 6, label_side=UP)
        self.own(brk)
        self.say("One is brk. It changes the location of the end of the heap, called the break.",
                 late(1.0, FadeIn(brk)), late(3.0, self.terms.note("break")))
        # S15.5
        chip_b = label("brk(addr)", 18, CPU_COLOR)
        chip_b = VGroup(SurroundingRectangle(chip_b, buff=0.08, corner_radius=0.06).set_stroke(CPU_COLOR, 2).set_fill(BG, 1), chip_b)
        chip_b.move_to(top + DOWN * 0.25 + RIGHT * 1.2)
        self.own(chip_b)
        with self.narrate("Give it a new address, and the heap grows, or shrinks."):
            self.play(FadeIn(chip_b), run_time=0.3)
            self.play(chip_b.animate.move_to(ob.get_top() + UP * 0.25 + RIGHT * 1.2), run_time=0.6)
            self.play(FadeOut(chip_b), brk.move_to_boundary(9), run_time=0.7)
            self.play(brk.move_to_boundary(7), run_time=0.6)
        # S15.6
        chip_s = label("sbrk(+n)", 18, CPU_COLOR)
        chip_s = VGroup(SurroundingRectangle(chip_s, buff=0.08, corner_radius=0.06).set_stroke(CPU_COLOR, 2).set_fill(BG, 1), chip_s)
        chip_s.move_to(top + DOWN * 0.25 + RIGHT * 1.2)
        self.own(chip_s)
        self.say("A cousin, sbrk, takes an increment instead. You should never call either yourself: let the library do it, or "
                 "you'll make something go horribly wrong.",
                 Succession(FadeIn(chip_s, run_time=0.3), chip_s.animate(run_time=0.6).move_to(ob.get_top() + UP * 0.25 + RIGHT * 1.2),
                            FadeOut(chip_s, run_time=0.3)), late(2.0, brk.move_to_boundary(9)), late(3.0, prof.change("worried")))
        # S15.7
        cells, at = anon_strip()
        self.say("There's another way to get memory from the OS: mmap().",
                 late(0.8, LaggedStart(*[GrowFromPoint(c, ob.get_center()) for c in cells], lag_ratio=0.15)))
        # S15.8
        self.say("It can create an anonymous region inside your program, one that isn't tied to any file, but to swap space, "
                 "something we'll see later. You can then treat it like a heap and manage it.",
                 late(0.8, self.terms.note("anonymous region")), late(0.8, FadeIn(at)))
        # S15.9
        self.say("So when I call malloc(), the OS isn't even involved?", stu.change("curious"))
        # S15.10
        nb = heap_block(d.heap, 7, 2, MINT)
        self.own(nb)
        self.say("Often not. The library hands out pieces of what it already has, and only asks the OS when it runs out.",
                 prof.change("explaining"), late(1.5, FadeIn(nb, scale=0.7)))
