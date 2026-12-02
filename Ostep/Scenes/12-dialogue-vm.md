# 12 — A Dialogue on Memory Virtualization · Scene breakdown
> Script: Ostep/Scripts/12-dialogue-vm.md · Scenes: 10 · Est. duration: ~3:50

## Visual overview
- **Core visual idea: the monster in the closet, then the first rule.** A dialogue episode: the two
  hosts carry the story and *one* small prop world sits between them at a time. Each world is cleared
  before the next one arrives. The arc: closet with a blue Memory "monster" → staircase roadmap
  (base/bounds, TLBs, page tables, modern VM) → the first rule (a dashed "virtual" arrow) → the
  series' **Illusion split**, now with memory (three processes each see a big private memory; one
  real Memory column) → the two reasons (a roomy address space vs. a cramped memory; walls between
  processes) → recap → teaser on the address space that episode 13 opens with.
- **Spoken lines are dialogue.** The full text is in the captions. A speech/thought bubble appears
  only for a punchline of at most 6 words; otherwise the speaker changes expression.
- **Key terms (unveils): none.** 12 is a dialogue; its terms are unveiled in 13 (*address space*,
  *virtual address*) and 15. Term notes: *virtual address* (S05), *physical address* (S06),
  *address space* (S07), *isolation* (S08). A docked note lasts 2 s and fades by itself.
- Callbacks: the illusion split and virtual copies (04, 01–03), the Memory column, the OS token and
  "kill the offending process" (06), the padlock (07), the recap layout (11).
- Props used: SectionBadge, Memory, `address_space_16kb` (new, owned by 13, built now), IllusionSplit,
  GearPair, Process, Padlock, KernelToken, EyeIcon, CPU, TermHighlight (notes only), `book_icon`,
  `x_mark`, `tick_mark`, `question_mark`, `make_translucent`. Characters: Professor, Student, Process.

### Persistent assignments
| Thing | Look | Notes |
|---|---|---|
| Process **A** | `Process(label="A", color=PROCESS_COLORS[0])` coral | The errant program in S08. |
| Process **B** | `PROCESS_COLORS[1]` mint | The innocent neighbour in S08. |
| Process **C** | `PROCESS_COLORS[2]` gold | Third process in S06. |
| Real memory | `Memory(...)`, solid `MEM_COLOR` | Always solid. |
| Virtual memory | `make_translucent` copy, dashed outline | Always the "pretend" look. |
| Address space | `address_space_16kb(addresses=False)`, translucent | Same column episode 13 opens with (code / heap / free / stack). |
| Hosts | `host_pair`: dialogue mode S01–S03 and S10; corner mode S04–S09 | Content in corner mode stays in x ∈ [−4.9, 4.9], y ∈ [−1.5, 2.4]. |
| Section badge | `SectionBadge("12 · Memory Dialogue", VIRT)` at (−6.6, 3.6) | From S01 to S10 #2. |

**Zones:** nothing but the badge and the docked term in y > 2.55. No crux card (the dialogue chapter
has no crux box; the question is posed in dialogue).

## Scenes

### S01 — Are we done?   (beats: B01) · ~0:15
**Purpose:** set the tone and the opening question: virtualization is not over.
**Starts with:** empty (cut from 11's end card "Next: 12 · Dialogue on Memory Virtualization").
**Layout:** dialogue mode. "NO!" glyph at (0, 0.9), between the hosts.

| # | Narration (exact words the action lands on) | On screen / animation |
|---|---|---|
| 1 | "So, are we done with virtualization?" | Hosts `FadeIn` at dialogue positions, looking at each other (stays → hand-off). Badge `Write`s top-left (stays → hand-off). Student → curious; a small `question_mark` (0.4) above his head (out: #2). |
| 2 | "No!" | Professor → surprised. "NO!" (bold, 60, `VIRT`) `GrowFromCenter` at (0, 0.9) (out: #3). The "?" `FadeOut`; the Student jolts back (shift left 0.15 and back). |
| 3 | "Hey, no reason to get so excited." | "NO!" `FadeOut`. Student → frustrated. |
| 4 | "I was just asking a question. Students are supposed to do that, right?" | Student → neutral, a shrug bob (up 0.1 and back). Pause 0.5 s. |

**Element ledger:**
| Element | In (row) | Out (row / scene) | Exit |
|---|---|---|---|
| Hosts (dialogue) | #1 | stays → hand-off | — |
| Section badge | #1 | stays → hand-off | — |
| "?" over Student | #1 | #2 | `FadeOut` |
| "NO!" glyph | #2 | #3 | `FadeOut` |

**Characters:** Student curious → frustrated → neutral; Professor neutral → surprised.
**Bridge:** 11 ended on "Next time." over an end card for this episode; the Student's opening
question is that thread: "So, are we done with virtualization?"
**Ends with:** badge; hosts in dialogue mode (Student neutral, Professor surprised), looking at each other.
**Implementation notes:** no crux card on purpose. The first line starts as the hosts fade in.

### S02 — Good questions   (beats: B02) · ~0:20
**Purpose:** the Professor's rule for questions; the Student deflates.
**Starts with:** badge; hosts in dialogue mode (Student neutral, Professor surprised), looking at each other.
**Layout:** sailboat glyph above the Student at (−2.6, 0.9); two tick tags between the hosts at (0, 1.1) and (0, 0.5).

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "Well, professors always say that." | Professor → explaining. A tiny sailboat (full sail, two wind arcs) fades in above the Student, bobbing (out: #4). |
| 2 | "But what they really mean is: ask questions, *if* they are good questions, *and* you have actually put a little thought into them." | Two tags appear one by one between the hosts: `tick_mark` + "good" (on "good questions") and `tick_mark` + "some thought" (on "a little thought"), font 24 (out: #3). |
| 3 | "Well, that sure takes the wind out of my sails." | Tags `FadeOut`. Student → sad. The wind arcs fade and the sail goes limp (`Transform` to a sagging polygon); the boat sinks 0.15. |
| 4 | "Mission accomplished." | Professor → happy, a small proud bob. Sailboat `FadeOut`. Pause 0.5 s. |

**Element ledger:**
| Element | In (row) | Out (row / scene) | Exit |
|---|---|---|---|
| Sailboat (hull, sail, wind arcs) | #1 | #4 (wind arcs #3) | `FadeOut` (arcs fade in #3, sail `Transform`s limp) |
| Tick tags ×2 | #2 | #3 | `FadeOut` |

**Characters:** Professor explaining → happy; Student neutral → sad.
**Bridge:** picks up the Student's "Students are supposed to do that, right?" with "Well, professors always say that."
**Ends with:** badge; hosts in dialogue mode (Student sad, Professor happy).
**Implementation notes:** sailboat = local helper in `common.py` (hull polygon, sail polygon, two `Arc`s); `limp_sail()` builds the sagging target.

### S03 — The monster in the closet   (beats: B03, first part) · ~0:15
**Purpose:** "we're not done: memory is the monster."
**Starts with:** badge; hosts in dialogue mode (Student sad, Professor happy).
**Layout:** a **closet** at (0, 0.9): frame 1.8 × 2.6 (`DIM`), dark interior, a door panel hinged on its
left edge. Inside: a mini `Memory(cells=4, width=0.9, height=1.8, addresses=False)` with two `EyeIcon`s
(width 0.3) on its top cell (the monster). A small CPU chip at (−1.8, 2.0).

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "In any case, we are not nearly done." | Professor → explaining. The closet (door closed, monster hidden behind the door) `FadeIn` at center (stays → hand-off). Student → neutral. |
| 2 | "You have just seen how to virtualize the CPU." | A CPU chip (size 0.6) with a green `tick_mark` on it `FadeIn`s at (−1.8, 2.0) (out: #3). |
| 3 | "But there is a big monster waiting in the closet:" | CPU chip `FadeOut`. The door swings open (squashes toward its hinge, 1 s); the eyes open inside (`open_lids`). Student → surprised. |
| 4 | "memory." | The monster column scales 1 → 1.25 out of the dark (overshoot); its eyes look at the Student. Pause 0.5 s. |

**Element ledger:**
| Element | In (row) | Out (row / scene) | Exit |
|---|---|---|---|
| Closet (frame, interior, door) | #1 | S04 #1 | `FadeOut` |
| Memory monster (column + eyes) | #1 (hidden behind the door until #3) | stays → hand-off (eyes out S04 #1, column out S05 #1) | — |
| CPU chip + tick | #2 | #3 | `FadeOut` |

**Characters:** Professor explaining; Student neutral → surprised.
**Bridge:** "Mission accomplished" is the end of the joke; "In any case, we are not nearly done" goes back to the Student's original question.
**Ends with:** badge; hosts in dialogue mode (Student surprised, Professor explaining); open closet at (0, 0.9) with the monster column (scale 1.25, eyes open, looking at the Student).
**Implementation notes:** closet is a `common.py` builder `closet(open=False)`; the open state is built by the same builder for S04's start. Door animation: `door.animate.stretch_to_fit_width(0.25).move_to(hinge, LEFT)`.

### S04 — The roadmap   (beats: B03, second part) · ~0:30
**Purpose:** start simple (base and bounds), add TLBs and multi-level page tables, end with a real VM manager.
**Starts with:** badge; hosts in dialogue mode (Student surprised, Professor explaining); open closet at (0, 0.9) with the monster column (scale 1.25, eyes open, looking at the Student).
**Layout:** corner mode. **Staircase**: four treads 2.0 wide on a baseline y = −1.5, tops at y = −0.7, −0.1,
0.5, 1.1, centers x = −2.6, −0.6, 1.4, 3.4 (`MEM_COLOR` outline, fill 0.15). Labels sit **inside** each
tread's face (font 20), so the column standing on the tread never touches them. The memory column
(plain, scale 0.6, no eyes) starts at (−4.4, −0.4) on the floor left of step 1.

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "That sounds cool. Why is it so hard?" | Hosts glide to corner mode. Student → excited. Closet `FadeOut`; the eyes `FadeOut`; the column shrinks to scale 0.6 and slides to (−4.4, −0.4) (stays → hand-off). |
| 2 | "There are a lot of details, and you have to keep them straight in your head." | Professor → explaining. Student → confused with a thought bubble holding a tangled scribble (out: #3). |
| 3 | "So we start simple, with a technique called base and bounds," | Bubble removed (`remove_bubble`). Step 1 `GrowFromEdge(DOWN)` with "base/bounds" inside (stays → hand-off). The column hops onto step 1 (`hop_to`). Student → curious. |
| 4 | "and slowly add complexity." | Steps 2, 3, 4 grow one by one, 0.4 s apart, unlabeled (stays → hand-off). |
| 5 | "Later come TLBs and multi-level page tables." | "TLBs" writes inside step 2, "multi-level / page tables" (two lines) inside step 3 (stay → hand-off). |
| 6 | "We're only naming them for now." | Steps 2 and 3 (with labels) dim to opacity 0.4. |
| 7 | "Eventually, we'll describe a fully functional, modern virtual memory manager." | "modern VM" writes inside step 4 (stays → hand-off); the column hops up step 2, 3, 4. |
| 8 | "Neat!" | Student → excited, a small bounce. Pause 0.5 s. |

**Element ledger:**
| Element | In (row) | Out (row / scene) | Exit |
|---|---|---|---|
| Closet | S03 #1 | #1 | `FadeOut` |
| Monster eyes | S03 #1 | #1 | `FadeOut` |
| Memory column (plain, 0.6) | S03 #1 | stays → hand-off | — |
| Scribble thought bubble | #2 | #3 | `remove_bubble` |
| Steps 1–4 | #3, #4 | stays → hand-off | — |
| Step labels ×4 | #3, #5, #7 | stays → hand-off | — |

**Characters:** Student surprised → excited → confused → curious → excited; Professor explaining.
**Bridge:** the Student answers the monster: "That sounds cool. Why is it so hard?"
**Ends with:** badge; hosts in corner mode (Student excited, Professor explaining); staircase with labels (steps 2–3 at opacity 0.4); memory column on step 4.
**Implementation notes:** `staircase()` builder in `common.py` returns steps and labels. Total on-screen text ≤ 8 words.

### S05 — The first rule   (beats: B04) · ~0:25
**Purpose:** the one rule to start with: every address a program generates is a **virtual address**.
**Starts with:** badge; hosts in corner mode (Student excited, Professor explaining); staircase with labels (steps 2–3 at opacity 0.4); memory column on step 4.
**Layout:** Process A (running, scale 0.9) with its feet at (−3.0, −0.8); a real `Memory(cells=6, width=1.2,
height=3.0, addresses=False)` at (2.6, 0.5); a translucent dashed "pretend cell" (same size as a cell)
offset 0.25 left and up from cell 2.

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "Any tips for a poor, sleep-deprived student?" | Staircase, labels and column `FadeOut`. Student → bored; three "z" letters rise above his head (out: #2). |
| 2 | "For the sleep, that's easy: sleep more, and party less." | z's `FadeOut`. Professor → happy. Student → sad. |
| 3 | "For virtual memory, start with this." | Professor → explaining. Student → neutral. Process A and the real Memory `FadeIn` (stay → hand-off). |
| 4 | "Every address generated by a user program is a" | A dashed `USER_COLOR` arrow grows from A toward the column, a mono "0x200" riding above it, and lands on the pretend cell, which fades in beside the real cell 2 (all three stay → hand-off). |
| 5 | "virtual address." | Term note: *virtual address* (fades by itself after 2 s). The dashed arrow pulses once (`Indicate`). Pause 1 s. |

**Element ledger:**
| Element | In (row) | Out (row / scene) | Exit |
|---|---|---|---|
| Staircase, labels, column | S04 | #1 | `FadeOut` |
| z letters ×3 | #1 | #2 | `FadeOut` |
| Process A | #3 | stays → hand-off | — |
| Real Memory (6 cells) | #3 | stays → hand-off | — |
| Dashed arrow + "0x200" | #4 | stays → hand-off (out S06 #1) | — |
| Pretend cell | #4 | stays → hand-off (out S06 #1) | — |
| Docked term "virtual address" | #5 | #5 + 2 s | fades by itself |

**Characters:** Student excited → bored → sad → neutral; Professor explaining → happy → explaining.
**Bridge:** "Neat!" closes the roadmap; the Student asks for "Any tips".
**Ends with:** badge; hosts in corner mode (Student neutral, Professor explaining); Process A at (−3.0, −0.8) (running, 0.9); real Memory at (2.6, 0.5); dashed arrow + "0x200" + pretend cell beside cell 2. Docked term already faded.

### S06 — An illusion   (beats: B05) · ~0:40
**Purpose:** each process sees its own big memory; the real one is shared; translation connects them (**physical address**).
**Starts with:** badge; hosts in corner mode (Student neutral, Professor explaining); Process A at (−3.0, −0.8) (running, 0.9); real Memory at (2.6, 0.5); dashed arrow + "0x200" + pretend cell beside cell 2.
**Layout:** `IllusionSplit(orientation="vertical", at=0.2)` with its default titles (y = 2.25). **Left half,
three rows** (y = 1.3, 0.2, −0.9): each row is a Process (scale 0.45, feet 0.3 below the row line) at
x = −4.6, then a **translucent horizontal memory bar** (2.6 × 0.55, dashed outline,
x from −4.0 to −1.4) with a mono "0x200" tag in its right third. The same tag in all three bars, at
the same place. **Right half:** one real Memory (the S05 column, moved to (3.4, 0.2), 1.4 × 3.0, six cells).
Small `GearPair` (scale 0.45) at (0.2, 0.2) on the divider.

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "The OS is just providing an illusion." | Dashed arrow, "0x200" and pretend cell `FadeOut`. The split draws (`IllusionSplit.draw()`; divider + titles, stay → hand-off). A shrinks to 0.45 and moves to row 1; the real Memory slides to (3.4, 0.2). |
| 2 | "Each process thinks it has its own large, private memory." | B and C `FadeIn` in rows 2 and 3 (stay → hand-off). Each process's bar grows out to the right (`GrowFromEdge(LEFT)`) and shimmers once (opacity 0.4 ↔ 0.8, like 04's virtual CPUs) (stay → hand-off). |
| 3 | "And with some hardware help," | Gears `FadeIn` on the divider and spin (stay → hand-off). |
| 4 | "the OS turns those pretend addresses into real" | The three "0x200" tags (stay → hand-off) write in, one per bar, each turning its process's color. |
| 5 | "physical addresses," | Term note: *physical address*. Three arrows (A coral, B mint, C gold) run from each bar's right end into the gears and out to **different** real cells (A → cell 0, B → cell 3, C → cell 5); each target cell fills with its process color (arrows and fills stay → hand-off). |
| 6 | "so it can find the data." | The three real cells pulse in turn (`Indicate`). Pause 0.5 s. |
| 7 | "Every address from a user program is virtual. Every address from a user program is virtual. Every..." | Student → confused, looking down-left; a tiny `DIM` italic mumble "every address is virtual..." fades in under his chin at (−6.6, −3.78), left-aligned (out: #9). |
| 8 | "What are you mumbling about?" | Professor → neutral, looking at the Student. |
| 9 | "Oh, nothing." | Mumble `FadeOut`. Student → neutral, looking at the Professor. Pause 0.5 s. |

**Element ledger:**
| Element | In (row) | Out (row / scene) | Exit |
|---|---|---|---|
| Dashed arrow, "0x200", pretend cell | S05 #4 | #1 | `FadeOut` |
| Split divider + titles | #1 | stays → hand-off (out S07 #1) | — |
| Processes A, B, C | S05 #3 / #2 | stays → hand-off (out S07 #1) | — |
| Virtual bars ×3 | #2 | stays → hand-off (out S07 #1) | — |
| Gears | #3 | stays → hand-off (out S07 #1) | — |
| "0x200" tags ×3 | #4 | stays → hand-off (out S07 #1) | — |
| Mapping arrows ×3 + filled cells | #5 | stays → hand-off (out S07 #1) | — |
| Real Memory | S05 #3 | stays → hand-off (out S07 #1) | — |
| Docked term "physical address" | #5 | #5 + 2 s | fades by itself |
| Mumble text | #7 | #9 | `FadeOut` |

**Characters:** Professor explaining → neutral; Student neutral → confused → neutral.
**Bridge:** "virtual address" was just named; "The OS is just providing an illusion" says why the address is pretend.
**Ends with:** badge; hosts in corner mode (both neutral); the full split (divider + titles; A, B, C with their bars and "0x200" tags; gears; three arrows; real Memory with cells 0, 3, 5 filled coral, mint, gold). Docked term faded.
**Implementation notes:** the same "0x200" in three bars landing in three different physical places is the whole point (no table). The bars are horizontal so the arrows never cross a neighbour's tag. Arrows: two straight segments each (bar end → gear left edge, gear right edge → cell left edge, with tip); `allow_overlap` for the divider under the gears. The mumble is captions plus the tiny text under the chin (a bubble would cover row 3's tag).

### S07 — Why the illusion? Ease of use   (beats: B06) · ~0:35
**Purpose:** the first reason: a big, contiguous **address space** is easy to program in.
**Starts with:** badge; hosts in corner mode (both neutral); the full split (divider + titles; A, B, C with their bars and "0x200" tags; gears; three arrows; real Memory with cells 0, 3, 5 filled coral, mint, gold).
**Layout:** left (−2.4, 0.4): **roomy** `address_space_16kb(addresses=False)` scaled to height 3.4, translucent
(virtual look). Right (2.6, 0.4): **cramped** `Memory(cells=3, width=1.2, height=1.4, addresses=False)` with
five small colored squares jammed into it. Bracket on the right side of the roomy column (x ≈ −1.4).

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "Anyway, why does the OS want to provide this illusion again?" | The whole split `FadeOut` (divider, titles, processes, bars, tags, gears, arrows, real Memory). Student → curious. A big `question_mark` (0.9) at (0, 0.4) (out: #2). |
| 2 | "Mostly ease of use." | "?" `FadeOut`. Professor → explaining. The roomy address space `FadeIn` at left (stays → hand-off). |
| 3 | "The OS gives each program the view that it has a large, contiguous address space to put its code and data into." | Term note: *address space* (on "address space"). The four regions glow top to bottom (code, heap, free, stack); a thin bracket on the right of the column with "one big block" (font 20) beside it (out: #6). |
| 4 | "So, as a programmer, you never have to ask "where should I store this variable?"" | A small yellow box "x" drops into the free region (`hop_to`) and settles (stays → hand-off). A `tick_mark` appears beside it (out: #6). |
| 5 | "The space is large, with lots of room." | The free region pulses softly. |
| 6 | "Life gets much trickier if you have to squeeze everything into a small, crowded memory." | Bracket, label and tick `FadeOut`. The cramped memory with its five squares `FadeIn` at right (stays → hand-off). A second "x" box tries to drop in, bounces off and `FadeOut`s in the same row; a red `x_mark` flashes over the cramped memory and stays (stays → hand-off). Student → frustrated. |

**Element ledger:**
| Element | In (row) | Out (row / scene) | Exit |
|---|---|---|---|
| Whole split (all S06 elements) | S06 | #1 | `FadeOut` |
| Big "?" | #1 | #2 | `FadeOut` |
| Roomy address space | #2 | stays → hand-off (out S08 #1) | — |
| Docked term "address space" | #3 | #3 + 2 s | fades by itself |
| Bracket + "one big block" | #3 | #6 | `FadeOut` |
| "x" box (in free) | #4 | stays → hand-off (out S08 #1) | — |
| Tick | #4 | #6 | `FadeOut` |
| Cramped memory + 5 squares | #6 | stays → hand-off (out S08 #1) | — |
| Second "x" box | #6 | #6 | bounces off, `FadeOut` |
| Red x_mark | #6 | stays → hand-off (out S08 #1) | — |

**Characters:** Student neutral → curious → frustrated; Professor neutral → explaining.
**Bridge:** "Oh, nothing" ends the mumbling; "Anyway, why does the OS want to provide this illusion again?" goes back to the illusion just shown.
**Ends with:** badge; hosts in corner mode (Student frustrated, Professor explaining); roomy address space at (−2.4, 0.4) with the "x" box in its free region; cramped memory at (2.6, 0.4) with the red x_mark.
**Implementation notes:** this is the same AS16 look episode 13 uses, without addresses, so 13 continues from it. No thought bubble here (the old "Where do I put x?" bubble is dropped; the red x says it).

### S08 — Isolation   (beats: B07) · ~0:45
**Purpose:** the second reason: **isolation** and protection; the OS enforces it, even by killing.
**Starts with:** badge; hosts in corner mode (Student frustrated, Professor explaining); roomy address space at (−2.4, 0.4) with the "x" box in its free region; cramped memory at (2.6, 0.4) with the red x_mark.
**Layout:** two boxes 2.6 × 2.8 centered at (−2.4, 0.5) (coral outline) and (2.4, 0.5) (mint outline).
Inside each: a small `Memory(cells=3, width=0.8, height=1.5, addresses=False)` at the box's upper right,
the process (scale 0.6) at its lower left. B's middle cell holds "7". The wall: a vertical dashed line at
x = 0 from y = −0.9 to 1.9; the `Padlock` (size 0.5) sits on the wall's top at (0, 2.15), below the top band.

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "Why else?" | Roomy address space, "x", cramped memory and red x `FadeOut`. Student → curious. |
| 2 | "Well, isolation and protection are big deals too." | Term note: *isolation*. The two boxes with A and B `FadeIn` (stay → hand-off; A leaves in #8). |
| 3 | "We don't want one errant program to read," | A long coral arrow stretches from A across the gap to B's "7" (out: #5); a copy of "7" slides back next to A (out: #5). Professor → worried. |
| 4 | "or worse overwrite, some other program's memory, do we?" | The arrow punches the cell: "7" becomes a red "?!" (`set_content`); B → blocked. |
| 5 | "Probably not." | Rewind: the cell goes back to "7", arrow and copy `FadeOut`/retract. The dashed wall `Create`s at x = 0 and a closed red `Padlock` drops on its top (both stay → hand-off). Student → neutral. B → ready. |
| 6 | "Unless it's a program written by someone you don't like." | Student → excited, looking at A. A short coral arrow pokes at the wall and bounces back, `FadeOut` in the same row; the padlock wobbles. |
| 7 | "Hmm. I think we may need to add a class on morals and ethics to your schedule." | Professor → worried. A small `book_icon` "Ethics" with a "+" pops above the Student (out: #8). |
| 8 | "Maybe we should. But remember, it's not me who taught us that the proper OS response to errant behavior is to kill the offending process!" | Book `FadeOut`. A red `KernelToken` "OS" drops onto A (stays → hand-off); A → zombie, then A `Transform`s into a small tombstone (stays → hand-off). Professor → surprised. Pause 1 s. |

**Element ledger:**
| Element | In (row) | Out (row / scene) | Exit |
|---|---|---|---|
| Roomy AS, "x", cramped memory, red x | S07 | #1 | `FadeOut` |
| Docked term "isolation" | #2 | #2 + 2 s | fades by itself |
| Box A (frame + memory) | #2 | stays → hand-off (out S09 #1) | — |
| Box B (frame + memory + B) | #2 | stays → hand-off (out S09 #1) | — |
| Process A | #2 | #8 | `Transform` into the tombstone |
| Reach arrow + "7" copy | #3 | #5 | `FadeOut` |
| Wall + padlock | #5 | stays → hand-off (out S09 #1) | — |
| Poke arrow | #6 | #6 | bounces, `FadeOut` |
| Ethics book + "+" | #7 | #8 | `FadeOut` |
| OS token | #8 | stays → hand-off (out S09 #1) | — |
| Tombstone | #8 | stays → hand-off (out S09 #1) | — |

**Characters:** Student frustrated → curious → neutral → excited; Professor explaining → worried → surprised.
**Bridge:** the Student's "Why else?" asks for the second reason right after "ease of use".
**Ends with:** badge; hosts in corner mode (Student excited, Professor surprised); box A with the tombstone and the OS token where A stood; box B intact (B ready, "7"); the dashed wall with the closed padlock.
**Implementation notes:** p07 `Padlock` (closed = protected), p06 `KernelToken` ("kill the offending process" callback). Tombstone = local helper (dim rounded-top rectangle with a cross). The padlock sits at y ≤ 2.2.

### S09 — Recap   (beats: B08) · ~0:20
**Purpose:** four takeaways, one clean list.
**Starts with:** badge; hosts in corner mode (Student excited, Professor surprised); box A with the tombstone and the OS token where A stood; box B intact (B ready, "7"); the dashed wall with the closed padlock.
**Layout:** header "Into memory" (`VIRT`, font 34) at (−3.0, 2.1). Lines left-aligned at x = −4.6 (font 28), y = 1.2, 0.3,
−0.6, −1.5. One icon per line at x = 3.8.

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "So, what do we carry into memory?" | Boxes, tombstone, token, wall and padlock `FadeOut`. Both hosts → neutral. Header writes in (stays → hand-off). |
| 2 | "One: it is the next monster, and we will tame it in small steps." | Line 1 "1. Memory: the next monster" + a mini closet icon (stay → hand-off). |
| 3 | "Two: every address a program generates is virtual." | Line 2 "2. Every address is virtual" + a dashed arrow icon with "0x200" (stay → hand-off). |
| 4 | "Three: the OS, with hardware help, turns it into a real one." | Line 3 "3. OS + hardware translate it" + mini gears with an arrow into a cell (stay → hand-off). |
| 5 | "And the reasons? Ease of use, and protection." | Line 4 "4. Why: ease of use, protection" + a closed `Padlock` (stay → hand-off). Hold 1.5 s. |

**Element ledger:**
| Element | In (row) | Out (row / scene) | Exit |
|---|---|---|---|
| S08 stage (boxes, tombstone, token, wall, padlock) | S08 | #1 | `FadeOut` |
| Header | #1 | stays → hand-off (out S10 #1) | — |
| Lines ×4 + icons ×4 | #2–#5 | stays → hand-off (out S10 #1) | — |

**Characters:** both neutral, looking at the list.
**Bridge:** the joke ends on "kill the offending process!"; the Narrator steps back: "So, what do we carry into memory?"
**Ends with:** badge; hosts in corner mode (both neutral); recap header, four lines and four icons.
**Implementation notes:** same layout family as 11's recap; ≈ 21 words on screen. `build_recap()` in `common.py` is shared with S10's start.

### S10 — Teaser: address spaces   (beats: B09) · ~0:12
**Purpose:** hook into 13: what does a private memory look like?
**Starts with:** badge; hosts in corner mode (both neutral); recap header, four lines and four icons.
**Layout:** dialogue mode. Center (0, 0.8): a translucent `address_space_16kb(addresses=False)` at height 2.6;
a big `question_mark` (0.7) at (1.2, 1.7), right of the column, clear of the Professor.

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "So what does one of these private memories actually look like?" | Recap header, lines and icons `FadeOut`. Hosts glide to dialogue mode. Student → curious. The translucent address space `FadeIn` and shimmers (out: #2); the "?" `GrowFromCenter` (out: #2). |
| 2 | "Let's find out. Next time: address spaces." | Professor → happy. Address space, "?", hosts and badge `FadeOut` (0.6 s). End card: `VIRT` dot + "Next: 13 · Address Spaces" centered (stays → hand-off). Hold 2 s. |

**Element ledger:**
| Element | In (row) | Out (row / scene) | Exit |
|---|---|---|---|
| Recap header, lines, icons | S09 | #1 | `FadeOut` |
| Address space (translucent) | #1 | #2 | `FadeOut` |
| "?" | #1 | #2 | `FadeOut` |
| Hosts, badge | S01 | #2 | `FadeOut` |
| End card | #2 | stays → hand-off (episode end) | — |

**Characters:** Student curious; Professor happy.
**Bridge:** the recap ends on "Ease of use, and protection"; the Student turns it into the next question.
**Ends with:** the end card "Next: 13 · Address Spaces" alone on BG. (13 opens with a cut to empty.)
**Implementation notes:** same AS16 look as S07 and episode 13's address space.

## New assets needed
- **`address_space_16kb()`** (shared, owner 13, `ostep_lib/props/p13_addrspace.py`): built now because 12
  is the first user. Spec in `_shared-assets-12-15.md` and `13-vm-intro.md`. 12 uses
  `address_space_16kb(addresses=False)` scaled, plus `make_translucent`.
- Local helpers in `Ostep/Manim/12-dialogue-vm/common.py`: sailboat + limp sail (S02), closet with a
  hinged door (S03), staircase (S04), tombstone (S08), recap builder (S09/S10), z letters.
- Reused: `EyeIcon` (p10), `Padlock` (p07), `KernelToken` (p06), `book_icon`, `tick_mark`, `x_mark`,
  `question_mark` (ov_icons), `GearPair`, `IllusionSplit`.

## Open questions
- **S06 uses horizontal translucent memory bars** for the three private memories (instead of tall
  columns), so the three translation arrows never cross another process's "0x200" tag. The real
  memory stays a tall column. Keep, or prefer tall columns with arrows drawn one at a time?
- **Gags** (NO!, sailboat, z's, ethics book) are kept but each leaves before the next prop arrives.
  Trim if the episode runs over 4 minutes.
- **S08's kill gag** (OS token + tombstone): too dark for a light dialogue?
- **Recap and teaser** (S09, S10) are additions to the book's dialogue, as in 11.
