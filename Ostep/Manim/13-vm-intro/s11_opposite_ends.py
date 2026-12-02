import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import *  # noqa: E402,F401,F403


class S11OppositeEnds(Ep13Scene):
    def construct(self):
        stu, prof = self.world("curious", "explaining")
        asp, cw, bar, x, p = build_s10_end()
        self.add(asp, cw, bar, x, p)
        self.solid(asp)
        # S11.1
        self.say("Both of these grow and shrink while the program runs, so where do we put them?",
                 late(0.6, asp.animate(run_time=1.0).move_to(AS_AT)), FadeOut(VGroup(cw, bar, x, p)))
        # S11.2
        self.say("At opposite ends.", glow(asp, 1, MEM_COLOR),
                 glow(asp, 3, MEM_COLOR), min_time=1.4)
        # S11.3
        with self.narrate("The heap starts just after the code, at one kilobyte, and grows down."):
            self.play(Indicate(asp.addresses[1], color=CPU_COLOR), run_time=0.8)
            self.play(asp.grow_heap(GROW), run_time=1.0)
            arrows = asp.region_arrows()
            self.play(GrowArrow(arrows[0]), run_time=0.5)
        # S11.4
        with self.narrate("The stack starts at the bottom, at sixteen kilobytes, and grows up."):
            self.play(Indicate(asp.addresses[4], color=CPU_COLOR), run_time=0.8)
            self.play(asp.grow_stack(GROW), run_time=1.0)
            arrows = VGroup(arrows[0], asp.region_arrows()[1])
            self.play(GrowArrow(arrows[1]), run_time=0.5)
        # S11.5
        self.say("Each has room to grow, and the free space in the middle is shared.",
                 glow(asp, 2, MEM_COLOR, run_time=1.2))
        # S11.6
        self.say("One honest note. This layout is a convention. You could arrange things differently,",
                 prof.change("explaining"), stu.change("neutral"))
        # S11.7
        fc = asp.free.get_center()
        ghost = DashedVMobject(Rectangle(width=0.8, height=0.42).set_stroke(DIM, 3), num_dashes=16)
        ghost.move_to(fc + UP * 0.55 + LEFT * 0.28)
        gt = label("stack 2", 14, DIM).move_to(ghost)
        g = VGroup(ghost, gt)
        tag = ep_tag("threads → Ep. 26").move_to(P3(2.5, -0.6))
        self.allow_overlap(g, asp, "the ghost stack is drawn inside the free region")
        self.say("and when we get to threads, several stacks will have to share one address space, so this neat picture "
                 "will stop working.", late(1.5, FadeIn(g)), late(2.5, FadeIn(tag, shift=LEFT * 0.2)))
        # S11.8
        self.say("And real programs hold other things too, like statically initialized variables. We're ignoring those for now.",
                 FadeOut(g), FadeOut(tag))
