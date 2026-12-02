"""Preview sheet for the episode-15 address-translation props.

    python -m manim -ql -s ostep_lib/props/p15_preview.py P15PropSheet
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from manim import *  # noqa: E402,F401
from ostep_lib import *  # noqa: E402,F401


class P15PropSheet(Scene):
    def construct(self):
        apply_style(self)
        st = TranslationStage(label=True)
        self.add(st, st.formula)
        self.add(AddressChip("128").move_to([-0.6, -1.6, 0]), AddressChip("32,896", "physical").move_to([1.0, -1.6, 0]))
