"""Voiceover: turn each narration line into a cached audio clip with its real length.

``NarratedScene.say``/``narrate`` call :func:`line_audio` when the env var ``OSTEP_VOICE``
names a backend (``tools/render.py --voice`` sets it).  Without it nothing here runs and
the scene keeps the old words/2.5 s timing, silent.

* **Who speaks** comes from the episode script (``Ostep/Scripts/<ep>.md``): the line's text is
  looked up among the ``**Professor** (mood): ...`` / ``**Narrator (V.O.):** ...`` turns.  Pass
  ``who=`` to ``say``/``narrate`` when the lookup can't tell (a line not in the script).
* **Cast**: :data:`CAST` maps each speaker to a backend voice and speed.
* **Pronunciation**: :data:`SAY_AS` rewrites terms before they reach the engine.
* **Cache**: ``.cache/voice/<backend>/<hash>.wav`` keyed by backend, voice, speed and the spoken
  text, so only changed lines are synthesized again.

Backends implement ``synth(text, voice, speed) -> (samples, sample_rate)``; only Kokoro exists
for now (``kokoro-onnx``, CPU, model files in ``.cache/models/kokoro``).
"""
import hashlib
import json
import os
import re
from functools import lru_cache
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CACHE = ROOT / ".cache" / "voice"
TAIL = 0.25          # breath after each line, seconds
TURN_GAP = 0.4       # extra pause before a line when the speaker changes (a natural hand-over)

# speaker -> backend -> (voice, speed)
CAST = {
    "Narrator":  {"kokoro": ("am_michael", 1.0)},
    "Professor": {"kokoro": ("bm_george", 1.0)},
    "Student":   {"kokoro": ("am_eric", 1.05)},
    "Computer":  {"kokoro": ("am_echo", 0.95)},
}
DEFAULT_SPEAKER = "Narrator"

# mood tag in the script -> speed multiplier (a small touch of acting)
MOOD_SPEED = {"excited": 1.06, "happy": 1.03, "surprised": 1.05, "sad": 0.94, "thinking": 0.96,
              "confused": 0.97, "worried": 1.02}

# term -> how to say it (regex, case-sensitive, whole words)
SAY_AS = {
    r"\bOSTEP\b": "oh step",
    r"\bTLBs\b": "T L Bs",
    r"\bTLB\b": "T L B",
    r"\bMMU\b": "M M U",
    r"\bPTEs?\b": lambda m: "P T E" + ("s" if m.group(0).endswith("s") else ""),
    r"\bVPN\b": "V P N",
    r"\bPFN\b": "P F N",
    r"\bmalloc\b": "mal-lock",
    r"\bfree\(\)": "free",
    r"\bKB\b|\bkB\b": "kilobytes",
    r"\bMB\b": "megabytes",
    r"\bGB\b": "gigabytes",
    r"\bI/O\b": "I O",
    r"\bUNIX\b": "Unix",
    r"\bPID\b": "P I D",
}


# --------------------------------------------------------------------------- backends
class Kokoro:
    name = "kokoro"

    def __init__(self):
        from kokoro_onnx import Kokoro as K
        d = ROOT / ".cache" / "models" / "kokoro"
        model, voices = d / "kokoro-v1.0.onnx", d / "voices-v1.0.bin"
        if not model.exists():
            raise FileNotFoundError(
                f"{model} missing: download kokoro-v1.0.onnx and voices-v1.0.bin from "
                "https://github.com/thewh1teagle/kokoro-onnx/releases/tag/model-files-v1.0")
        self.k = K(str(model), str(voices))

    def synth(self, text, voice, speed):
        return self.k.create(text, voice=voice, speed=speed, lang="en-us")


BACKENDS = {"kokoro": Kokoro}


@lru_cache(None)
def backend(name):
    return BACKENDS[name]()


# --------------------------------------------------------------------------- script lookup
_TURN = re.compile(r"^\*\*([A-Z][A-Za-z ]*?)(?: \(V\.O\.\))?(?::\*\*|\*\*)\s*(?:\(([^)]*)\))?:?\s*(.*)")


def _norm(s):
    s = re.sub(r"[*_`]", "", str(s)).lower().replace("’", "'")
    return " ".join(re.sub(r"[^a-z0-9' ]+", " ", s).split())


@lru_cache(None)
def script_turns(ep):
    """[(speaker, mood, normalized text)] for every spoken turn in the episode's script."""
    path = ROOT / "Ostep" / "Scripts" / f"{ep}.md"
    if not path.exists():
        return []
    turns, cur = [], None
    for line in path.read_text(encoding="utf-8").splitlines():
        m = _TURN.match(line)
        if m:
            cur = [m.group(1).strip(), (m.group(2) or "").strip(), m.group(3)]
            turns.append(cur)
        elif cur and line.strip() and not line.startswith(("#", ">", "|", "---")):
            cur[2] += " " + line.strip()
        else:
            cur = None
    return [(s, mood, _norm(t)) for s, mood, t in turns]


class Speakers:
    """Finds who says a line, walking the script in order (a short "Exactly." matches the next
    turn that contains it, not the first one in the episode)."""

    def __init__(self, ep):
        self.turns = script_turns(ep)
        self.cursor = 0

    def find(self, text):
        n = _norm(text)
        if not n or not self.turns:
            return DEFAULT_SPEAKER, "", False
        hits = [i for i, (_, _, t) in enumerate(self.turns) if n in t]
        if hits:
            i = next((h for h in hits if h >= self.cursor), hits[0])
        else:   # edited since the script: the turn sharing most of the words
            words = set(n.split())
            score = lambda t: len(words & set(t.split())) / len(words)
            i = max(range(len(self.turns)), key=lambda j: (score(self.turns[j][2]), j >= self.cursor))
            if score(self.turns[i][2]) < 0.6:
                return DEFAULT_SPEAKER, "", False
        self.cursor = i
        return self.turns[i][0], self.turns[i][1], True


# --------------------------------------------------------------------------- synthesis
def spoken(text):
    t = re.sub(r"[*_`]", "", str(text))
    for pat, rep in SAY_AS.items():
        t = re.sub(pat, rep, t)
    return " ".join(t.split())


def line_audio(text, speaker, mood="", backend_name=None):
    """(wav path, seconds) for ``text`` said by ``speaker``; synthesized once, then cached."""
    name = backend_name or os.environ.get("OSTEP_VOICE", "kokoro")
    cast = CAST.get(speaker, CAST[DEFAULT_SPEAKER])
    voice, speed = cast.get(name) or CAST[DEFAULT_SPEAKER][name]
    speed = round(speed * MOOD_SPEED.get(mood.split(",")[0].strip().lower(), 1.0), 3)
    say = spoken(text)
    key = hashlib.sha1(json.dumps([name, voice, speed, say]).encode()).hexdigest()[:16]
    wav, meta = CACHE / name / f"{key}.wav", CACHE / name / f"{key}.json"
    if wav.exists() and meta.exists():
        return wav, json.loads(meta.read_text())["seconds"]
    import numpy as np
    import soundfile as sf
    samples, sr = backend(name).synth(say, voice, speed)
    samples = np.asarray(samples, dtype=np.float32)
    wav.parent.mkdir(parents=True, exist_ok=True)
    sf.write(wav, samples, sr)
    secs = len(samples) / sr
    meta.write_text(json.dumps({"text": say, "voice": voice, "speed": speed, "seconds": secs}))
    return wav, secs


def enabled():
    return bool(os.environ.get("OSTEP_VOICE"))
