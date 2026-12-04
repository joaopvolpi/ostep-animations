# 01–03 — Overview: What Is an Operating System? · Scene breakdown
> Script: Ostep/Scripts/01-03-overview.md · Scenes: 24 · Est. duration: ~14:00

## Visual overview
- **Core metaphor: the system stack.** It's built in S05: hardware at the bottom (CPU, Memory,
  Disk), the OS as a band in the middle, programs (Process creatures) on top. It returns in every
  piece of the episode: the demos zoom into one part of the hardware row, and the map (S23) is
  that same stack with the three pieces attached to it.
- **Signature motif: the peach → Illusion split.** One physical thing, many virtual copies.
  The peach (S07–S08) is the cartoon version. The `cpu` (S10) and `mem` (S12) demos are the same
  picture with real hardware. Episode 04 calls back to the peach on its CPU, so the peach design
  must stay identical.
- **Each of the three pieces gets a four-part rhythm:** (1) run a tiny program from the book in a
  terminal, (2) a surprising output, (3) what's really happening, drawn as the mechanism moving,
  (4) its crux card. Viewers learn the pattern and anticipate the reveal.
- **Section accent switches per piece:** neutral `INTRO` for S01–S06 and S18–S24, `VIRT` orange
  for S07–S12, `CONC` cyan for S13–S14, `PERS` green for S15–S17. The section badge's dot and the
  term-highlight underline follow it.
- Props used (from the bible): Crux card, Aside/Tip card, Term highlight, Section badge, CPU, Memory,
  Disk, Timeline, User/Kernel boundary, Illusion split, Code block. Characters: Professor, Student,
  Computer, Process.

### Persistent assignments
| Thing | Look | Notes |
|---|---|---|
| Process **A / B / C / D** (`cpu` demo, S10) | `PROCESS_COLORS[0..3]`: coral, mint, gold, sky; labels "A"…"D" | **Same as episode 04**, so the callback in 04's S03 matches. |
| Peach eaters (S07–S08) | Four Processes in the same four colors, no labels | Foreshadows A–D. |
| `mem` processes (S11–S12) | PID 24113 = `PROCESS_COLORS[4]` (lilac), PID 24114 = `PROCESS_COLORS[5]` (pink); labels "PID 24113", "PID 24114" (font 18) | |
| Threads T1 / T2 (S13–S14) | `Process(...)` scaled ×0.65, colors `PROCESS_COLORS[1]` / `PROCESS_COLORS[3]`, labels "T1", "T2" | A stand-in until a Thread character exists (see Open questions). |
| The peach | Circle r = 0.55, fill `#FFB07A`, a darker `#F88017` crease arc, small green leaf (two arcs, `PERS`) | Reused in episode 04's S06. Define it once in `ostep_lib/props`. |
| CPU home | `CPU_COLOR` chip 1.4 × 1.4 at **(0, 0.6)** in "world" scenes | Same as 04. |
| Characters | Library standard host positions: corner = scale 0.75 at (∓5.8, −2.8), dialogue = scale 1.0 at (∓2.6, −1.2); the Professor faces left | S07–S08 also use a larger "peach mode" (`peach_hosts`). |
| Section badge | Top-left (−6.6, 3.6): accent dot + "01–03 · Overview", font 22, `DIM` | The dot color follows the current section accent. Appears in S04. |
| Term highlight | Unveil (`terms.show`: veil, term at center, docks top-right) for the 4 key terms only; every other term is a note (`terms.note`: slides into the dock). The docked term fades by itself 2 s after landing. | Key terms (unveils): *operating system (OS)*, *virtualization*, *concurrency*, *persistence*. *Process* and *system call* are unveiled in the episodes that teach them (04, 05/06), so here they are notes. |
| Terminal | Rounded rect, fill `#111111`, `DIM` stroke, monospace text, `TEXT` output and `DIM` prompt; standard size 5.6 × 3.6 | New asset; also used in 05. |
| System stack | Hardware row y = −2.3 (CPU at −3, Memory at 0, Disk at 3, each scale 0.6); OS band y = −0.9, 10 × 0.8, `KERNEL_COLOR` fill 0.25 + stroke, label "Operating System"; programs row y = 0.8 | New recurring prop; S05, S06, S17, S23. |

## Scenes

### S01 — Welcome   (beats: B01, lines 1–2) · ~0:20
**Purpose:** meet the two hosts; set the tone.
**Starts with:** empty (BG); both hosts off-screen at dialogue height (Professor 6.5 to the right, Student 6.5 to the left).
**Bridge:** cold open (first scene of the series).
**Layout:** dialogue mode. Title at (0, 2.6).

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "Welcome! This is a series about operating systems," | Professor walks in to (2.6, −1.2), turns happy and wiggles (stays → hand-off). |
| 2 | "based on a book called Operating Systems: Three Easy Pieces." | Title `Write`s at (0, 2.6), then the credit line fades in under it (both stay → hand-off). |
| 3 | "I'm here to teach you what you need to know. I'm called "Professor". Who are you?" | Name tag "Professor" pops under the Professor (out: #3, `FadeOut`); Professor looks to the left edge. |
| 4 | "Hi, Professor! I'm called "Student", as you might have guessed. And I'm ready to learn!" | Student hops in twice to (−2.6, −1.2), turns excited (stays → hand-off); name tag "Student" (out: #4, `FadeOut`); the two look at each other. |

**Element ledger:**
| Element | In (row) | Out (row / scene) | Exit |
|---|---|---|---|
| Professor | #1 | stays → hand-off | — |
| Title + credit | #2 | S02 #1 (credit) / S03 #1 (title) | `FadeOut` |
| "Professor" name tag | #3 | #3 | `FadeOut` |
| Student | #4 | stays → hand-off | — |
| "Student" name tag | #4 | #4 | `FadeOut` |

**Characters:** Professor (neutral → happy), Student (excited).
**Ends with:** title + credit line; hosts in dialogue mode (Student excited, Professor happy), looking at each other.

### S02 — Three easy pieces   (beats: B01, lines 3–9) · ~0:50
**Purpose:** introduce the three ideas and their colors.
**Starts with:** S01 end state.
**Bridge:** picks up the Student's "ready to learn!" with the first question: "First question: why three easy pieces?"
**Layout:** the title shrinks to the top (`small_title`). Three piece cards in a row at y ≈ 1.0 (x = −4, 0, 4).

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "First question: why three easy pieces?" | Title shrinks to its small form (stays → S03 #1); credit `FadeOut`; Student curious; "Three Easy Pieces" `Indicate`s. |
| 2 | "Richard Feynman gave famous lectures on physics, … Six Easy Pieces." | Professor explaining. Book "Six Easy Pieces · Feynman" fades in at (−1.2, 1.4) (out: #4). |
| 3 | "We're doing three easy pieces on operating systems." | The Six book slides left and dims to 40%; book "Three Easy Pieces · OS" fades in at (1.6, 1.4) (out: #4). |
| 4 | "Which is fitting, since operating systems are about half as hard as physics." | The Three book `Indicate`s; both books `FadeOut`. |
| 5 | "So what are the pieces?" | Student curious, Professor neutral. |
| 6–8 | "Virtualization." / "Concurrency." / "Persistence. Learn those three ideas, and you learn how an operating system works." | The three piece cards `GrowFromCenter` one per word (stay → hand-off); Professor proud. |
| 9 | "How it decides what program runs next on a CPU." | Mini CPU icon with a hopping process pops into card 1 (part of the card from now on). |
| 10 | "How it copes when memory overflows." | Mini memory column spilling cells pops into card 1. |
| 11 | "How it keeps many things happening at once from tripping over each other." | Two mini threads linked to one cell pop into card 2. |
| 12 | "And how it stores information on disks." | Mini disk pops into card 3 and spins. |
| 13 | "I have no idea what you're talking about, really." | Student confused; a "?" at (0, 2.45) (out: #14). |
| 14 | "Good! That means you're in the right place." | Professor happy; the "?" pops (`FadeOut`, scale up). |

**Element ledger:**
| Element | In (row) | Out (row / scene) | Exit |
|---|---|---|---|
| Small title | #1 | S03 #1 | `FadeOut` |
| Six Easy Pieces book + label | #2 | #4 | `FadeOut` |
| Three Easy Pieces book + label | #3 | #4 | `FadeOut` |
| Piece cards ×3 (with icons) | #6–#12 | stays → hand-off | — |
| "?" | #13 | #14 | `FadeOut` (pop) |

**Characters:** Student (excited → curious → confused), Professor (happy → explaining → neutral → proud → happy).
**Ends with:** small title; the three piece cards with their mini icons; hosts in dialogue mode (Student confused, Professor happy).
**Implementation notes:** the cards are `piece_cards()` in `common.py`, reused by S03, S13, S18 and S23.

### S03 — I hear, I see, I do   (beats: B01, lines 10–15) · ~0:35
**Purpose:** the series motto; the Student surprises the Professor.
**Starts with:** S02 end state.
**Bridge:** from "you're in the right place" to how to learn: "And what's the best way to learn this stuff?"
**Layout:** the cards shrink to a strip at the top (`card_strip`). Motto lines centered around y = 1.

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "And what's the best way to learn this stuff?" | Student curious; cards shrink into the top strip (stays → hand-off); small title `FadeOut`. |
| 2 | "Watch, think, and then do. Write real code that solves real problems." | Professor explaining; code-editor glyph at (0, 1.0) with a blinking cursor (out: #2, `FadeOut`). |
| 3 | "As Confucius said…" | Professor's speech bubble "As Confucius said…" (out: #4). |
| 4 | ""I hear and I forget."" | Student excited cuts in; the bubble is removed; line 1 `Write`s (stays → hand-off). |
| 5 | ""I see and I remember."" | Line 2 `Write`s, then glows and turns `INTRO` (stays → hand-off). |
| 6 | ""I do and I understand." Or something like that." | Line 3 `Write`s (stays → hand-off). |
| 7 | "How did you know what I was going to say?!" | Professor surprised. |
| 8 | "It seemed to follow. Also, the philosopher Xunzi is actually a better source for that quote." | Student neutral. |
| 9 | "Well. I think we're going to get along just fine." | Professor happy; hold 1 s. |

**Element ledger:**
| Element | In (row) | Out (row / scene) | Exit |
|---|---|---|---|
| Card strip | #1 | S04 #1 | `FadeOut` |
| Editor glyph | #2 | #2 | `FadeOut` |
| Speech bubble | #3 | #4 | `remove_bubble` |
| Motto lines ×3 + glow | #4–#6 | S04 #1 | `FadeOut` |

**Characters:** Student (confused → curious → excited → neutral), Professor (happy → explaining → surprised → happy).
**Ends with:** card strip at the top; the three motto lines (line 2 glowing, `INTRO`); hosts in dialogue mode (Student neutral, Professor happy).

### S04 — Fetch, decode, execute   (beats: B02) · ~0:50
**Purpose:** what a running program does: the Von Neumann loop.
**Starts with:** S03 end state.
**Bridge:** "Let's start at the bottom." Leaves the motto and goes to the machine.
**Layout:** hosts go to corner mode. CPU at left (−2.8, 0.4), FDE ring under it, instruction memory column at right; badge appears.

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "Let's start at the bottom. What happens when a program runs?" | Strip, motto lines and glow `FadeOut`; hosts glide to corner mode; badge fades in, CPU and memory `Create` (all stay → hand-off); then the FDE ring fades in (stays → hand-off). |
| 2 | "Something very simple. The processor fetches an instruction from memory." | PC arrow beside cell 0 (stays → hand-off); the word "fetch" writes, then docks; FETCH lights; the cell's text flies into the CPU die (out: #3). |
| 3 | "It decodes it, figuring out which instruction this is." | The flown text becomes "ADD" (out: #4); DECODE lights; "decode" writes and docks. |
| 4 | "Then it executes it: add two numbers, access memory, check a condition, jump to a function." | EXECUTE lights; "2 + 3 → 5" pops in the die and `Indicate`s (out: #4, `FadeOut`); "execute" writes and docks. |
| 5 | "Then it moves on to the next instruction. And the next." | Two full cycles: PC steps down, a copy flies in and fades (each copy out in its own cycle). |
| 6 | "Millions, these days billions, of times per second," | Counter above the CPU (out: #8); cycles speed up; ring blur flashes (out: #6) while the counter rushes to 3,000,000,000. |
| 7 | "until the program finishes." | PC reaches the last cell, which `Indicate`s; the ring dims. |
| 8 | "That's the Von Neumann model of computing." | Counter `FadeOut`; Term note: *Von Neumann model*. |
| 9 | "Modern processors play some wild tricks under the hood … one instruction at a time, in order." | Colored dashes jitter inside the die (out: #9, removed under the curtain); a curtain card with a neat FDE ring drops over the CPU, caption "the appearance: one at a time, in order" (all out: #10). |
| 10 | "Sounds simple." | Student bored; curtain, neat ring and caption `FadeOut` upward. |
| 11 | "It is. Until you want to run more than one of them." | Professor thinking; two more programs slide in at the right (stay → hand-off); dashed arrows from them to the machine's edge (stay → hand-off). |

**Element ledger:**
| Element | In (row) | Out (row / scene) | Exit |
|---|---|---|---|
| Section badge | #1 | chrome (series) | — |
| CPU, memory column | #1 | S05 #1 | `ReplacementTransform` into the stack's CPU / memory |
| FDE ring | #1 | S05 #1 | `FadeOut` (leftovers) |
| PC arrow | #2 | S05 #1 | `FadeOut` (leftovers) |
| Fetched text / "ADD" / "2 + 3 → 5" | #2–#4 | #3, #4, #4 | `ReplacementTransform`, `FadeOut` |
| Cycle copies | #5–#6 | same row | `FadeOut` |
| Counter | #6 | #8 | `FadeOut` |
| Ring blur | #6 | #6 | `FadeOut` |
| Dashes | #9 | #9 | removed under the curtain |
| Curtain + neat ring + caption | #9 | #10 | `FadeOut` |
| Two more programs + dashed arrows | #11 | S05 #1 | programs → processes (`ReplacementTransform`); arrows `FadeOut` |

**Characters:** hosts go to corner mode in #1; Student (neutral → bored), Professor (happy → thinking).
**Ends with:** corner mode (Student bored, Professor thinking); badge; CPU, FDE ring, memory column with the PC on its last cell; two more programs at the right with dashed arrows; docked term faded.

### S05 — Enter the operating system   (beats: B03, paragraphs 1–2) · ~0:45
**Purpose:** introduce the OS as the layer between programs and hardware; virtualization.
**Starts with:** S04 end state.
**Bridge:** "It is. Until you want to run more than one of them." → "While a program runs, a lot of other things are going on,"
**Layout:** the system stack: hardware row y = −2.3 (CPU, memory, disk), OS band y = −0.9, programs row y = 0.8.

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "While a program runs, a lot of other things are going on," | CPU and memory transform into the hardware row, a disk rises in, the program lists become processes B and C and process A drops in (all stay → hand-off); ring, PC and arrows `FadeOut`. |
| 2 | "all with one goal: making the system easy to use." | The three hardware pieces `Indicate` in turn. |
| 3 | "There's a body of software in charge of that." | A "?" at (0, 2.0) (out: #3, `FadeOut` right after the line). |
| 4 | "It lets you run programs, even many at once." | Each process hops. |
| 5 | "It lets programs share memory and talk to devices." | Six dashed lines from processes to memory and disk, tangled (out: #8). |
| 6 | "That software is the operating system, or OS." | OS band + label slide in (stay → hand-off); the tangled lines `Transform` into tidy routes through the band; Term unveil: *operating system (OS)*. |
| 7 | "Its main technique is called virtualization." | Term unveil: *virtualization*. |
| 8 | "The OS takes a physical resource, like the processor, memory or a disk," | Routes `FadeOut`; tag "physical" left of the CPU (stays → hand-off); a CPU copy floats up into the band (out: #9). |
| 9 | "and transforms it into a more general, more powerful, easier-to-use virtual form of itself." | The copy splits into three virtual CPUs (stay → hand-off), tag "virtual" (stays → hand-off); a memory copy becomes three virtual memories (stay → hand-off). |
| 10 | "That's why the OS is sometimes called a virtual machine." | Band label → "Operating System · a virtual machine", Term note: *virtual machine*, label back to "Operating System". |

**Element ledger:**
| Element | In (row) | Out (row / scene) | Exit |
|---|---|---|---|
| Stack (hardware row, band, label) | #1, #6 | stays → hand-off | — |
| Processes A, B, C | #1 | stays → hand-off | — |
| "?" | #3 | #3 | `FadeOut` |
| Tangled lines → routes | #5 | #8 | `FadeOut` |
| "physical" tag | #8 | S06 #1 | `FadeOut` |
| Virtual CPUs ×3, virtual memories ×3, "virtual" tag | #9 | S06 #1 | `FadeOut` |

**Characters:** corner mode; Student bored, Professor thinking (no changes).
**Ends with:** corner mode (Student bored, Professor thinking); badge; stack with processes A, B, C; virtual CPUs and memories with their "physical"/"virtual" tags; docked term faded.

### S06 — The crux, the API, the manager   (beats: B03, crux + paragraphs 3–5) · ~0:45
**Purpose:** the crux of virtualization; system calls; resource manager; the naming gag.
**Starts with:** S05 end state.
**Bridge:** from "sometimes called a virtual machine" straight into the question it raises: "So, the crux is: How to virtualize resources?"
**Layout:** the stack stays; the crux card writes at (0, 0.8) over a veiled scene, then docks to the strip.

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "So, the crux is: How to virtualize resources?" | Virtual copies and tags `FadeOut`; a scrim veils the scene; the crux card writes (stays → docks in #2). |
| 2 | "What mechanisms and policies? How, efficiently? What hardware support?" | The follow-up fades in; the card docks to the crux strip as the veil lifts (strip stays → hand-off). |
| 3 | "To let you tell this virtual machine what to do, … the OS offers a few hundred system calls." | Doors `run`, `malloc`, `open` appear on the band's top edge (out: #8); an arrow from A to `run` (out: #3, `FadeOut`); `run` `Indicate`s; Term note: *system calls*. |
| 4 | "We sometimes say it provides a standard library to applications." | Band label → "a standard library", Term note: *standard library*, label back. |
| 5 | "And because many programs share the CPU, … It hands those resources out efficiently and fairly." | Band label → "a resource manager"; a hand lifts a CPU token to A, B, C, A in turn (each out in its own step, `FadeOut`); Term note: *resource manager*. |
| 6 | "Fun fact: early names for the OS were "the supervisor" and even "the master control program"." | Label back to "Operating System"; tag "the supervisor" drops in (out: #6); the band label and tag `FadeOut`, "MASTER CONTROL PROGRAM" glows on a darker band (out: #7). |
| 7 | "The second one sounded a little overzealous, so "operating system" won." | A red X stamps it; it tumbles off the bottom (removed); the band calms; "Operating System" label fades back in; doors `FadeOut`; Student excited. |

**Element ledger:**
| Element | In (row) | Out (row / scene) | Exit |
|---|---|---|---|
| Crux veil | #1 | #2 | `FadeOut` as the card docks |
| Crux card → strip | #1 | S07 #1 | `FadeOut` |
| Doors ×3 | #3 | #7 | `FadeOut` |
| Request arrow | #3 | #3 | `FadeOut` |
| Hand + token | #5 | #5 (each pass) | `FadeOut` |
| "the supervisor" tag | #6 | #6 | `FadeOut` |
| MCP title + X | #6, #7 | #7 | falls off-screen, removed |

**Characters:** corner mode; Student (bored → excited), Professor (thinking → explaining).
**Ends with:** corner mode (Student excited, Professor explaining); badge; crux strip; stack with "Operating System" label and processes A, B, C; docked term faded.

### S07 — The peach   (beats: B04, lines 1–5) · ~0:40
**Purpose:** the physical/virtual idea, as a cartoon.
**Starts with:** S06 end state.
**Bridge:** the Student asks what the new word means: "But what is virtualization, oh noble Professor?"
**Layout:** hosts in "peach" mode (larger, lower); table line across the middle; four eaters on it.

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "But what is virtualization, oh noble Professor?" | Stack, processes and crux strip `FadeOut`; badge turns `VIRT`; hosts grow into peach mode; they look at each other, Student curious. |
| 2 | "Imagine we have a peach." | Professor explaining; table line `Create` (stays → hand-off); the peach drops onto it (stays → hand-off). |
| 3 | "A peach?" | Student confused. |
| 4 | "A peach. Call it the physical peach." | Tag "physical" under the table (stays → hand-off); Term note: *physical*. |
| 5 | "Now, many eaters would like to eat this peach." | Four eaters hop in from both sides (stay → hand-off) and look at the peach; Student curious. |
| 6 | "What we'd like is to give each of them their own peach, so they're all happy." | A virtual peach copies out of the peach above each eater (stay → hand-off); eaters turn "ready", look at their own peach and bounce. |
| 7 | "These are virtual peaches. We create many virtual peaches out of the one physical peach." | Tag "virtual" above each copy (stays → hand-off); Term note: *virtual*. |
| 8 | "The important part is the illusion: to each eater, it looks like they have a real peach of their own." | View cones from each eater to its copy (stay → hand-off); the real peach dims to 50%. |

**Element ledger:**
| Element | In (row) | Out (row / scene) | Exit |
|---|---|---|---|
| Table, "physical" tag | #2, #4 | S08 #6 | `FadeOut` |
| Peach | #2 | S08 #6 | `ReplacementTransform` into the right-side peach |
| Eaters ×4 | #5 | S08 #6 | `ReplacementTransform` into the right-side eaters |
| Virtual peaches ×4 + "virtual" tags | #6, #7 | S08 #6 | `FadeOut` |
| View cones | #8 | S08 #4 | `FadeOut` |

**Characters:** peach mode; Student (excited → curious → confused → curious), Professor (explaining).
**Ends with:** peach mode (Student curious, Professor explaining); badge (`VIRT`); table, dimmed peach, "physical" tag; four eaters ("ready", each looking at its virtual peach); virtual peaches with "virtual" tags; view cones; docked term faded.

### S08 — Snatch the peach   (beats: B04, lines 6–11) · ~0:45
**Purpose:** time sharing as a trick, then the illusion split.
**Starts with:** S07 end state.
**Bridge:** the Student restates the illusion as a question: "So you're sharing the peach, and they don't even know it?"
**Layout:** peach mode, then corner mode with the illusion split (left: what each eater sees; right: what really happens).

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "So you're sharing the peach, and they don't even know it?" | Student curious. |
| 2 | "Exactly." | Professor happy. |
| 3 | "But there's only one peach. If I were sharing a peach, I think I'd notice." | Student frustrated; the virtual peaches flicker three times. |
| 4 | "Ah, but most of the time eaters are napping, or doing something else." | Professor proud; cones `FadeOut`; three eaters doze ("blocked"). |
| 5 | "So you snatch the peach away and give it to someone else for a while." | The peach turns solid and hops eater to eater, faster each time; the holder turns "running", the others doze. |
| 6 | "And so we create the illusion of many virtual peaches: one for each person!" | Hosts glide to corner mode; table, tag, copies and tags `FadeOut`; eaters and peach shrink to the right half; the illusion split draws and the left half fills with eaters each holding a peach (stay → hand-off); the peach hops between the right-side eaters and lands on a CPU spot. |
| 7 | "Sounds like a bad campaign slogan." | Student bored; campaign poster over the left half (out: #7, `FadeOut`). |
| 8 | "You're talking about computers, right?" | — |
| 9 | "Right. Let's take a real one." | Professor happy; the right-side peach becomes a CPU and the eaters become processes A–D (stay → hand-off). |

**Element ledger:**
| Element | In (row) | Out (row / scene) | Exit |
|---|---|---|---|
| Illusion split + left eaters/peaches | #6 | S09 #1 | `FadeOut` |
| Right-side peach → CPU | #6, #9 | S09 #1 | `FadeOut` |
| Right-side eaters → processes A–D | #6, #9 | S09 #1 | `FadeOut` |
| Campaign poster | #7 | #7 | `FadeOut` |

**Characters:** peach mode → corner mode in #6; Student (curious → frustrated → bored), Professor (explaining → happy → proud → happy).
**Ends with:** corner mode (Student bored, Professor happy); badge; illusion split with the left eaters; CPU with processes A–D on the right; docked term faded.

### S09 — A tiny program: `cpu`   (beats: B05, lines 1–2) · ~0:30
**Purpose:** the first demo program, run once.
**Starts with:** S08 end state.
**Bridge:** "Right. Let's take a real one." → "Here's a tiny program called cpu."
**Layout:** code block at the left, terminal at the right (`S09_TERM_POS`).

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "Here's a tiny program called cpu." | Split, left eaters, CPU and A–D `FadeOut`; the `cpu.c` code block and its title write in (stay → hand-off). |
| 2 | "All it does is wait for one second, print the word you gave it, and repeat. Forever." | A highlight bar walks the loop (out: #2); a small clock spins on `Spin` (out: #2); an output arrow points at `printf` (out: #2). |
| 3 | "Run it with "A" on a computer with one processor," | Terminal fades in (stays → hand-off); `./cpu "A"` types; the one-CPU glyph `Indicate`s. |
| 4 | "and every second you get… an A. Then another A. Not thrilling." | "A" prints four times, a beat apart; Student bored; `^C`, a fresh prompt; the terminal clears to an empty prompt. |

**Element ledger:**
| Element | In (row) | Out (row / scene) | Exit |
|---|---|---|---|
| `cpu.c` code + title | #1 | S10 #1 | `FadeOut` |
| Highlight bar, clock, output arrow | #2 | #2 | `FadeOut` |
| Terminal | #3 | stays → hand-off | — |
| Terminal lines | #3–#4 | #4 | `clear()` |

**Characters:** corner mode; Student (bored), Professor (happy).
**Ends with:** corner mode (Student bored, Professor happy); badge; code block + title; terminal with an empty prompt; docked term faded.

### S10 — Four at once, one CPU   (beats: B05, lines 3–7) · ~0:55
**Purpose:** the CPU illusion with real programs; policy.
**Starts with:** S09 end state.
**Bridge:** the boring single run sets up the twist: "Now let's run four of them at once: A, B, C and D."
**Layout:** terminal shrinks to the left (`S10_TERM`); CPU at the right (3.2, 1.0) with processes A–D in a row below it; a timeline of slots under them.

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "Now let's run four of them at once: A, B, C and D." | Code + title `FadeOut`; the terminal shrinks left; the command types; processes A–D pop up one per job line (stay → hand-off). |
| 2 | "One processor." | The CPU `GrowFromCenter`s with "×1" beside it (both stay → hand-off). |
| 3 | "And yet: A, B, D, C, A, B, D, C…" | Each letter's process hops onto the CPU while the terminal prints the letter and a colored slot fills the timeline (timeline and slots stay → hand-off); A hops back down at the end. |
| 4 | "All four seem to be running at the same time." | Student surprised, looking at the CPU. |
| 5 | "That's the peach, for real." | The peach flashes onto the CPU (out: #5, `FadeOut`); Student neutral. |
| 6 | "The OS, with some help from the hardware, creates an illusion: that the system has a very large number of virtual CPUs." | Four translucent virtual CPUs drop in above the processes, then a field of faint chips behind them (all out: #8); Term note: *illusion*. |
| 7 | "This is virtualizing the CPU, and it's the subject of the next several episodes." | Term note: *virtualizing the CPU*; tag "→ Ep. 04–10" right of the CPU (stays → hand-off). |
| 8 | "It also raises new questions. If two programs both want to run right now, which one should?" | Virtual CPUs and field `FadeOut`; B and C bump toward the CPU and wiggle; a "?" (out: #9). |
| 9 | "Questions like that are answered by a policy." | Term note: *policy*; a spotlight picks C (out: #9, `FadeOut`); "?" `FadeOut`; B hops back; C hops onto the CPU and turns "running". |
| 10 | "Deciding them is the OS's job as resource manager." | A small "resource manager" band rises under the scene at (2.35, −2.95) (stays → hand-off). |

**Element ledger:**
| Element | In (row) | Out (row / scene) | Exit |
|---|---|---|---|
| Terminal (small) | S09 | S11 #1 | `FadeOut` |
| CPU, "×1", processes A–D | #1–#2 | S11 #1 | `FadeOut` |
| Timeline + slots | #3 | S11 #1 | `FadeOut` |
| Peach | #5 | #5 | `FadeOut` |
| Virtual CPUs + chip field | #6 | #8 | `FadeOut` |
| "→ Ep. 04–10" tag | #7 | S11 #1 | `FadeOut` |
| "?" | #8 | #9 | `FadeOut` |
| Spotlight | #9 | #9 | `FadeOut` |
| "resource manager" band | #10 | S11 #1 | `FadeOut` |

**Characters:** corner mode; Student (bored → surprised → neutral), Professor (happy).
**Ends with:** corner mode (Student neutral, looking at the CPU; Professor happy); badge; small terminal; CPU with C on it, A, B, D below; "×1"; timeline with its slots; "→ Ep. 04–10" tag; resource-manager band; docked term faded.

### S11 — Memory is an array of bytes   (beats: B06, lines 1–3) · ~0:50
**Purpose:** physical memory; the `mem` program; PIDs.
**Starts with:** S10 end state.
**Bridge:** "Deciding them is the OS's job as resource manager." → "The CPU isn't the only thing the OS virtualizes. Now memory."
**Layout:** a 12-cell memory strip across the top of the content area (y ≈ 2.0) with addresses under it; code block at the left, terminal at the right (`S11_TERM_POS` = (3.4, −0.25)).

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "The CPU isn't the only thing the OS virtualizes. Now memory." | Everything from S10 `FadeOut`s; Term note: *physical memory*. |
| 2 | "Physical memory is simple. It's an array of bytes." | The strip builds cell by cell with values and addresses (stays → hand-off). |
| 3 | "To read, you give an address." | Arrow + "read 0x200000" over cell 1 (out: #3, `FadeOut`); the value flies out and fades. |
| 4 | "To write, you give an address and the data." | Arrow + "write 0x200004 ← 9" over cell 2 (out: #4, `FadeOut`); a 9 drops into cell 2. |
| 5 | "Every running program touches memory constantly, even just to fetch its own instructions." | Random cells pulse, three at a time. |
| 6 | "Here's another tiny program, mem." | `mem.c` code block + title write in (stay → hand-off). |
| 7 | "It asks for a little memory with malloc(), prints the address it got, stores a zero there," | A highlight bar steps through the code (out: #8); cell 1 turns lilac with a "p" label above it (stays → hand-off); its value becomes 0. |
| 8 | "and then once a second adds one and prints it." | The bar loops; cell 1 counts 1, 2; the bar `FadeOut`s. |
| 9 | "You might want to pause the video here to read the code." | Hold. |
| 10 | "Each line starts with the program's process identifier, or PID, a number unique to each running program." | Lilac process "PID 2134" rises next to the terminal spot (stays → hand-off); Term note: *process identifier (PID)*. |
| 11 | "Run it once: the memory is at address 0x200000, and the value counts 1, 2, 3, 4." | Terminal fades in (stays → hand-off); `./mem` types; the address line and "p: 1…4" print while cell 1 counts along. |

**Element ledger:**
| Element | In (row) | Out (row / scene) | Exit |
|---|---|---|---|
| Memory strip | #2 | S12 #1 | `ReplacementTransform` into the two process strips |
| Read arrow + label, flying value | #3 | #3 | `FadeOut` |
| Write arrow + label | #4 | #4 | `FadeOut` |
| `mem.c` code + title | #6 | S12 #1 | `ReplacementTransform` into the command tag |
| Highlight bar | #7 | #8 | `FadeOut` |
| "p" label | #7 | S12 #1 | `FadeOut` |
| PID 2134 process | #10 | S12 #1 | replaced by the two PID processes |
| Terminal | #11 | S12 #1 | `ReplacementTransform` into the command tag |

**Characters:** corner mode; Student (neutral, looking at where the CPU was), Professor (happy).
**Ends with:** corner mode (Student neutral, Professor happy); badge; strip (cell 1 lilac = 4, cell 2 = 9) with "p"; code + title; terminal with the run's five lines; PID 2134; docked term faded.

### S12 — Same address, different place   (beats: B06, lines 4–8) · ~0:55
**Purpose:** two copies, one address, separate memory: virtualizing memory.
**Starts with:** S11 end state.
**Bridge:** "Run it once…" → "Now run two copies at once."
**Layout:** horizontal illusion split: top = each process's 5-cell strip (x = ±2.75, y = 2.2) with its PID process at the side; bottom = physical memory strip.

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "Now run two copies at once." | Code, title and terminal fold into the tag "./mem & ./mem &" at (0, 3.25) (stays → hand-off); "p" `FadeOut`; the strip splits into two 5-cell strips, one per process, PIDs 24113 and 24114 at the sides (all stay → hand-off). |
| 2 | "Look at the addresses. Both say 0x200000. The same address!" | Cell 1 colors lilac / pink; a card "p = 0x200000" under each PID (stays → hand-off); both cards `Indicate`. |
| 3 | "And yet each one counts up on its own: 1, 1, 2, 2, 3, 3." | A small log box at (0, 1.15) (stays → hand-off); each process's cell counts in turn as its line appears in the log (old lines scroll out with `FadeOut`). |
| 4 | "They never interfere." | Hold. |
| 5 | "How can two programs use the same address without overwriting each other?" | Student confused. |
| 6 | "Because "the same address" isn't the same place." | Professor proud; the split draws; the physical strip and its label fade in below (stay → hand-off). |
| 7 | "Each process gets its own private virtual address space," | Dashed outlines around each process strip and its addresses, labeled "virtual address space" (stay → hand-off); Term note: *virtual address space*. |
| 8 | "and the OS maps it onto the real, physical memory." | Mapping arrows from each cell 1 down to two different physical cells (stay → hand-off); the physical cells color and count 3, 4, 5 with the strips. |
| 9 | "Same address on the outside, different bytes underneath. That's virtualizing memory." | Both arrows pulse; Term note: *virtualizing memory*. |

**Element ledger:**
| Element | In (row) | Out (row / scene) | Exit |
|---|---|---|---|
| "./mem & ./mem &" tag | #1 | S13 #1 | `FadeOut` |
| Process strips ×2, PID processes ×2, address cards ×2 | #1–#2 | S13 #1 | `FadeOut` |
| Log box + lines | #3 | S13 #1 | `FadeOut` |
| Split, physical strip + label | #6 | S13 #1 | `FadeOut` |
| Dashed outlines + labels | #7 | S13 #1 | `FadeOut` |
| Mapping arrows | #8 | S13 #1 | `FadeOut` |

**Characters:** corner mode; Student (neutral → confused), Professor (happy → proud).
**Ends with:** corner mode (Student confused, Professor proud); badge; the whole two-process picture (tag, strips, cards, log, split, physical strip, outlines, arrows); docked term faded.

### S13 — Two threads, one counter   (beats: B07, lines 1–7) · ~0:55
**Purpose:** concurrency: the threads demo goes wrong.
**Starts with:** S12 end state.
**Bridge:** "That's virtualizing memory." closes the first piece; "Second piece: concurrency." opens the next.
**Layout:** code block at the left; a counter cell at the right with threads T1 and T2 under it; a terminal under the code.

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "Second piece: concurrency." | The S12 picture `FadeOut`s; badge turns `CONC`; the Concurrency piece card flashes at (0, 2.0) (out: #1, `FadeOut`); Term unveil: *concurrency*. |
| 2 | "That's the name for a host of problems … It's juggling processes, after all." | A CPU, processes A–D and the caption "the OS juggles too" (all out: #2, `FadeOut`); the processes hop on and off the CPU. |
| 3 | "Today, any multi-threaded program meets them too." | Term note: *multi-threaded*. |
| 4 | "A thread is like a function running in the same memory as other functions, with more than one active at a time." | Dashed outline "one program · one memory" (out: #5) with T1 and T2 inside (stay → hand-off); Term note: *thread*. |
| 5 | "This program creates two threads. … the number of iterations is a command-line argument." | Code block + title write in (stay → hand-off); the outline `FadeOut`s; T1 and T2 hop to their spots; the counter cell and dashed links appear (stay → hand-off); four "+1"s rise along the links (each out in its step) as the counter goes 1…4. |
| 6 | "You might want to pause the video here to read the code." | Hold. |
| 7 | "Say we ask for a thousand iterations. Two threads, a thousand each. The final value?" | Terminal fades in (stays → hand-off); `./threads 1000` types; the counter spins up. |
| 8 | "Two thousand!" | Student excited; the counter nears 2000. |
| 9 | "Two thousand. Correct." | Counter lands on 2000 (green); a tick (out: #10); the terminal prints the result. |
| 10 | "Now loops equals a hundred thousand. We expect two hundred thousand…" | Tick `FadeOut`; `./threads 100000` types; "expected: 200000" above the cell (out: #13); the counter spins. |
| 11 | "and we get 143,012." | The counter lands on 143012 (red) and wiggles; the terminal prints "// huh??". |
| 12 | "Run it again: 137,298. Wrong, and wrong differently." | Same again: 137298, "// what the??". |
| 13 | "Huh?? It's the same program!" | Student frustrated; "expected" `FadeOut`. |

**Element ledger:**
| Element | In (row) | Out (row / scene) | Exit |
|---|---|---|---|
| Concurrency piece card | #1 | #1 | `FadeOut` |
| Juggling CPU, A–D, caption | #2 | #2 | `FadeOut` |
| Program outline + label | #4 | #5 | `FadeOut` |
| T1, T2 | #4 | S14 #1 | `FadeOut` |
| Code + title, counter cell, links | #5 | S14 #1 | `FadeOut` (the `counter++` line is lifted out first) |
| "+1" marks | #5 | #5 | `FadeOut` |
| Terminal | #7 | S14 #1 | `FadeOut` |
| Tick | #9 | #10 | `FadeOut` |
| "expected: 200000" | #10 | #13 | `FadeOut` |

**Characters:** corner mode; Student (confused → excited → frustrated), Professor (proud).
**Ends with:** corner mode (Student frustrated, Professor proud); badge (`CONC`); code + title; counter cell (137298, red) with T1/T2 and links; terminal showing the last run; docked term faded.

### S14 — Load, add, store   (beats: B07, lines 8–9 + crux) · ~0:55
**Purpose:** why the count is wrong: non-atomic increments; the concurrency crux.
**Starts with:** S13 end state.
**Bridge:** answers the Student's "Huh??": "Here's why."
**Layout:** the interleaving demo at center: one shared cell on top, a lane of three steps per thread, each thread's register.

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "Here's why. That one line of C, counter plus plus, … Here, it's three:" | Professor explaining; the `counter++` line lifts out of the code (its original hides) while code, cell, threads, links and terminal `FadeOut`; it splits into three instruction texts (out: #2, into the lane). |
| 2 | "load the value from memory into a register, add one, store it back." | The three texts become T1's lane; T2's lane, the cell, threads and registers fade in (the demo stays until #7); T1 runs load, add, store in slow motion; reset to 5. |
| 3 | "Those three don't happen atomically, all at once." | Term note: *atomically*; every step box `Indicate`s. |
| 4 | "So if the two threads interleave in the middle," | Step label fades in (part of the demo); the first five interleaved steps play. |
| 5 | "one update can overwrite the other." | The last steps play; a green "7" ghost appears and gets crossed (out: #7); caption "2 increments, +1 result" (out: #7). |
| 6 | "Which brings us to the real problem: How to build correct concurrent programs?" | A scrim veils the demo; the crux card writes at (0, 0.2) (stays → #7). |
| 7 | "Many threads, one memory: what primitives from the OS? from the hardware?" | The follow-up fades in; tag "→ Ep. 26–28" under the card (out: #7); the card docks while the veil, tag and the whole demo `FadeOut`; then the strip `FadeOut`s. |

**Element ledger:**
| Element | In (row) | Out (row / scene) | Exit |
|---|---|---|---|
| Lifted `counter++` line / three texts | #1 | #2 | become T1's lane |
| Interleaving demo (cell, lanes, registers, threads, step label) | #2 | #7 | `FadeOut` as the card docks |
| Ghost "7" + cross, caption | #5 | #7 | `FadeOut` |
| Crux veil | #6 | #7 | `FadeOut` |
| Crux card → strip | #6 | #7 | `FadeOut` |
| "→ Ep. 26–28" tag | #7 | #7 | `FadeOut` |

**Characters:** corner mode; Student (frustrated), Professor (proud → explaining).
**Ends with:** corner mode (Student frustrated, Professor explaining); badge (`CONC`) only; no docked term.

### S15 — Volatile vs persistent   (beats: B08, paragraphs 1–2) · ~0:35
**Purpose:** memory forgets; disks remember; the file system.
**Starts with:** S14 end state.
**Bridge:** after the concurrency crux, the third piece is named: "Third piece: persistence."
**Layout:** memory column at the left; disk with three files at the right (`S15_DISK_POS`); power switch between them.

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "Third piece: persistence." | Badge turns `PERS`; memory column, disk and files fade in (stay → hand-off); Term unveil: *persistence*; Student curious. |
| 2 | "Memory, the DRAM in your computer, is volatile." | "DRAM" title above the memory (stays → hand-off); Term note: *volatile*. |
| 3 | "Cut the power, or crash, and everything in it is gone." | Power switch (stays → hand-off) flips off; a dim veil over everything but the disk, files and switch (out: #4); the memory cells empty one by one. |
| 4 | "So we need hardware and software that store data persistently." | The switch flips on; the veil lifts; the files pulse green (the pulse ends faded, removed). |
| 5 | "The hardware is some kind of I/O device: a hard drive, or more and more often a solid-state drive." | "HDD" under the disk; an SSD slides in beside it (both stay → hand-off); Term note: *I/O device*. |
| 6 | "The software is the file system. It stores the files you create, reliably and efficiently." | A "file system" layer slides down over the disk (stays → hand-off); Term note: *file system*. |

**Element ledger:**
| Element | In (row) | Out (row / scene) | Exit |
|---|---|---|---|
| Memory column + DRAM title | #1–#2 | S16 #1 | `FadeOut` |
| Disk + files | #1 | S16 #1 | disk `ReplacementTransform`s into S16's disk; files `FadeOut` |
| Power switch | #3 | S16 #1 | `FadeOut` |
| Dim veil | #3 | #4 | `FadeOut` |
| File glow | #4 | #4 | pulse ends faded, removed |
| HDD label, SSD, file-system layer | #5–#6 | S16 #1 | `FadeOut` |

**Characters:** corner mode; Student (frustrated → curious), Professor (explaining).
**Ends with:** corner mode (Student curious, Professor explaining); badge (`PERS`); memory (empty), disk + files, HDD, SSD, file-system layer, switch on; docked term faded.

### S16 — Files are shared   (beats: B08, paragraph 3) · ~0:25
**Purpose:** unlike CPU and memory, the disk isn't private: files are shared.
**Starts with:** S15 end state.
**Bridge:** contrasts with the first piece: "Unlike the CPU and memory, the OS does not give each program a private virtual disk."
**Layout:** one disk at the bottom center; three processes (emacs, gcc, ./main) in a row above it, linked to it.

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "Unlike the CPU and memory, the OS does not give each program a private virtual disk." | S15's extras `FadeOut`; the disk moves to the bottom center; three processes fade in (stay → hand-off); a ghost "private disk?" under each (out: #1) gets crossed out (out: #1); both `FadeOut`. |
| 2 | "Files are meant to be shared." | Lines from each process to the disk (stay → hand-off); Term note: *shared*. |
| 3 | "You write main.c in an editor." | A `main.c` file comes out of emacs and drops onto the disk (stays → hand-off); note "(the book insists on Emacs)" under emacs (out: #5). |
| 4 | "The compiler reads it and writes an executable." | A ghost copy flies from the disk into gcc; gcc `Indicate`s; a `main` file comes out and drops onto the disk (stays → hand-off). |
| 5 | "Then you run that. Three programs, passing files along like a relay." | A ghost flies into ./main, which starts running; relay arcs emacs → gcc → ./main (out: #5); arcs and the note `FadeOut`. |

**Element ledger:**
| Element | In (row) | Out (row / scene) | Exit |
|---|---|---|---|
| Disk | S15 | S17 #1 | `ReplacementTransform` into S17's disk |
| Processes ×3 + names, links | #1–#2 | S17 #1 | `FadeOut` |
| Ghost disks + crosses | #1 | #1 | `FadeOut` |
| `main.c`, `main` files | #3–#4 | S17 #1 | `FadeOut` |
| Emacs note | #3 | #5 | `FadeOut` |
| Ghost copies | #4–#5 | same row | fade to nothing |
| Relay arcs | #5 | #5 | `FadeOut` |

**Characters:** corner mode; Student (curious), Professor (explaining).
**Ends with:** corner mode (Student curious, Professor explaining); badge (`PERS`); disk with `main.c` and `main`; three processes (./main running) linked to it; docked term faded.

### S17 — Three system calls, one crash   (beats: B08, paragraph 4 + crux + lines) · ~0:50
**Purpose:** what the file system does behind `open/write/close`; surviving crashes; the persistence crux.
**Starts with:** S16 end state.
**Bridge:** "Three programs, passing files along like a relay." → "In code, writing "hello world" to a file is three system calls:"
**Layout:** program A with its code block at the top; the OS band across the middle holding the file-system box and the device driver; the disk and its blocks below; the Computer at the left.

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "In code, writing "hello world" to a file is three system calls: open(), write(), close()." | S16's processes, links and files `FadeOut`; the disk moves into place; program A and the three-line code block write in; the OS band with its `syscall` door, file system, driver, cable and disk blocks slide in (all stay → hand-off). For each line a highlight bar (out: same step) and an envelope that drops through the door into the file system (out: same step). |
| 2 | "Behind them, the file system figures out where on disk the data goes, keeps its own bookkeeping," | File-system blocks flicker as it picks one (block 6 stays filled → hand-off); the ledger `Indicate`s and gets a tick (stays → hand-off). |
| 3 | "and talks to the device through a device driver." | A request envelope travels driver → disk (out: #3); the disk spins; a disk block fills and shows "hello world" (stays → hand-off); Term note: *device driver*. |
| 4 | "And it has to survive a crash in the middle of all that," | The Computer rises in (stays → hand-off); a second write starts; the block fills half green, half red (stays → hand-off), the Computer shows an error; a blue crash screen fills the frame for 1.6 s (out: #4, `FadeOut`). |
| 5 | "using tricks like journaling or copy-on-write." | Journal and cow icons with "→ Ep. 42" labels at the right (stay → hand-off); Term note: *journaling · copy-on-write*. |
| 6 | "Here's what the third part of the series has to figure out: How to store data persistently?" | A scrim veils the scene; the crux card writes at (0, 0.5) (stays → docks in #7). |
| 7 | "Correctly, fast, and reliably, even when hardware and software fail." | The follow-up fades in; the card docks to the strip as the veil lifts (strip stays → hand-off). |
| 8 | "So what happens to my file if it crashes halfway?" | Student surprised, looking at the half-written block, which `Indicate`s. |
| 9 | "Hold that thought for the whole third part of the series." | Professor happy; a "later!" sticky note on the block (stays → hand-off); the Computer goes idle. |

**Element ledger:**
| Element | In (row) | Out (row / scene) | Exit |
|---|---|---|---|
| Program A + code block | #1 | S18 #1 | `FadeOut` |
| OS band, door, file system, driver, cable, disk + blocks, ledger tick | #1–#3 | S18 #1 | `FadeOut` |
| Highlight bars, envelopes, request envelopes | #1, #3, #4 | same step | `FadeOut` |
| "hello world" block, half-written block, "later!" note | #3, #4, #9 | S18 #1 | `FadeOut` |
| Computer | #4 | S18 #1 | `FadeOut` |
| Crash screen | #4 | #4 | `FadeOut` |
| Journal / cow icons + labels | #5 | S18 #1 | `FadeOut` |
| Crux veil | #6 | #7 | `FadeOut` as the card docks |
| Crux card → strip | #6 | S18 #1 | `FadeOut` |

**Characters:** corner mode; Student (curious → surprised), Professor (explaining → happy); the Computer (busy → error → idle).
**Ends with:** corner mode (Student surprised, looking at the half-written block; Professor happy); badge (`PERS`); the whole file-system picture with the Computer and the "later!" note; crux strip; docked term faded.

### S18 — What makes a good OS?   (beats: B09) · ~1:05
**Purpose:** the design goals: abstraction, performance, protection, reliability (+ extras).
**Starts with:** S17 end state.
**Bridge:** sums up the three pieces before asking what a good one aims for: "So an OS virtualizes resources, handles concurrency, and stores files persistently."
**Layout:** the piece-card strip at the top; four goal frames in a row across the middle; extras row under them; a translucent "wish list" scroll behind everything at the end.

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "So an OS virtualizes resources, handles concurrency, and stores files persistently." | S17's picture `FadeOut`s; badge back to `INTRO`; Student curious; the three piece cards pop in (stay → shrink in #2). |
| 2 | "If we're going to build one, what should we aim for?" | The cards shrink into the strip at the top (stays → hand-off). |
| 3 | "First, abstractions that make the system easy to use. Abstraction is how we build anything big in computing." | Term note: *abstraction*. |
| 4 | "We write C without thinking about assembly," | A tower of layers (C, assembly, …) builds up (out: #6). |
| 5 | "assembly without thinking about logic gates, gates without thinking about transistors." | The lower layers light in turn. |
| 6 | (same line, end) | Frame 1 appears; the tower collapses into the "Abstraction" icon (frame + icon stay → hand-off). |
| 7 | "Second, performance." / "Virtualization is worth it, but not at any cost. We want to minimize the overheads, in extra time and in extra space." | Frame 2 with a stopwatch, then time/space bars (stay → hand-off); Term notes: *performance*, *minimize overheads*. |
| 8 | "Third, protection. One misbehaving program, malicious or just buggy, must not harm the others, or the OS itself." | Frame 3 with three processes between walls (stay → hand-off); Term note: *protection*; the middle process turns angry (stays → hand-off). |
| 9 | "The principle behind that is isolation." | The walls glow (stays → hand-off); Term note: *isolation*. |
| 10 | "Fourth, reliability. If the OS fails, everything fails, so it has to keep running." | Frame 4 with an ECG line (stay → hand-off); Term note: *reliability*; two pulses run along it. |
| 11 | "Add energy efficiency, security and mobility, and you have a long wish list." | Three small extras cards rise under the frames at y = −1.65 (stay → hand-off); the translucent scroll unrolls behind everything with "wish list" above its top rod (both stay → hand-off). |

**Element ledger:**
| Element | In (row) | Out (row / scene) | Exit |
|---|---|---|---|
| Piece cards → strip | #1–#2 | S19 #1 | `FadeOut` |
| Layer tower | #4 | #6 | `ReplacementTransform` into the Abstraction icon |
| Goal frames ×4 + icons (stopwatch, bars, walled processes, angry process, wall glow, ECG) | #6–#10 | S19 #1 | `FadeOut` |
| Extras cards ×3 | #11 | S19 #1 | `FadeOut` |
| Wish-list scroll + title | #11 | S19 #1 | `FadeOut` |

**Characters:** corner mode; Student (surprised → curious), Professor (happy).
**Ends with:** corner mode (Student curious, Professor happy); badge (`INTRO`); piece strip; four goal frames with icons; extras row; wish-list scroll and title; docked term faded.

### S19 — Just a library; the batch era   (beats: B10, paragraphs 1–2) · ~0:35
**Purpose:** history, part 1: libraries, mainframes, batch processing.
**Starts with:** S18 end state.
**Bridge:** "These ideas didn't arrive all at once. Engineers learned them the hard way." turns the wish list into history.
**Layout:** an era ribbon across the top of the content area with a marker; the mainframe at the left, a library shelf, the job on the machine, the operator.

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "These ideas didn't arrive all at once. Engineers learned them the hard way." | S18's picture `FadeOut`s; Student looks at the Professor; the era ribbon draws (stays → hand-off). |
| 2 | "In the beginning, the OS was just a library of handy routines, like I/O code, so programmers didn't have to write it themselves." | Mainframe and library shelf slide in (stay → hand-off); Term note: *just a library*. |
| 3 | "On the old mainframes, one program ran at a time." | One job (a process) appears on the machine (stays → hand-off). |
| 4 | "A human operator decided the order." | The operator steps in (stays → hand-off). |
| 5 | "Jobs were run in a batch." | Five punch-card jobs line up (out: #5 for three of them, which fly into the machine and fade; the other two out: #6); Term note: *batch processing*. |
| 6 | "Nobody sat at the machine interactively. It was simply too expensive to let it sit idle." | Remaining jobs `FadeOut`; an empty chair, crossed out, and a money meter (all out: #6, `FadeOut`). |

**Element ledger:**
| Element | In (row) | Out (row / scene) | Exit |
|---|---|---|---|
| Era ribbon + marker | #1 | S22 (stays to the end of the history) → S23 #1 | `FadeOut` |
| Mainframe, shelf, job, operator | #2–#4 | S20 #1 | `FadeOut` |
| Punch-card jobs | #5 | #5 / #6 | fly in and fade / `FadeOut` |
| Chair, X, money meter | #6 | #6 | `FadeOut` |

**Characters:** corner mode; Student (curious), Professor (happy).
**Ends with:** corner mode (Student curious, looking at the Professor; Professor happy); badge; era ribbon (marker at the start); mainframe, shelf, job, operator; docked term faded.

### S20 — The system call: crossing the line   (beats: B10, paragraph 3 + dialogue) · ~0:55
**Purpose:** protection through system calls; user/kernel mode; trap and return-from-trap.
**Starts with:** S19 end state.
**Bridge:** "It was simply too expensive to let it sit idle." → "Then came a realization: code that runs on behalf of the OS is special."
**Layout:** a user/kernel boundary across the frame at y ≈ −0.3; process A in the user zone, the disk and trap handler in the kernel zone; a privilege gauge at the right.

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "Then came a realization: code that runs on behalf of the OS is special." | Mainframe, shelf, job and operator `FadeOut`; the era marker moves to "Atlas"; process A and a disk fade in (stay → hand-off). |
| 2 | "If any program could read anywhere on the disk, privacy would be gone." | A's arm reaches the disk and grabs a red "someone else's" file (both out: #3). |
| 3 | "So the system call was invented, pioneered by the Atlas computer." | Arm and file `FadeOut`; the user/kernel boundary draws with its zones and labels (stays → hand-off); Term note: *system call*. |
| 4 | "It's not a normal procedure call." | An `f()` box with a call-and-return arc pair (arcs out: #5) and the label "procedure call" (box + label stay → hand-off). |
| 5 | "It jumps into the OS and raises the hardware privilege level." | Arcs `FadeOut`; the privilege gauge slides in (stays → hand-off). |
| 6 | "Applications run in user mode, where the hardware restricts what they can do: no direct disk I/O, no touching any memory they like." | Term note: *user mode*; A's arm hits the boundary and is turned back (the arm out: #6). |
| 7 | "A special trap instruction jumps to a trap handler set up by the OS," | Trap-handler box in the kernel zone (stays → hand-off); a dot crosses the line along the trap path, labeled "trap" (path + label stay → hand-off; dot out: #7); the handler `Indicate`s; Term note: *trap · trap handler*. |
| 8 | "and switches to kernel mode, with full access to the hardware." | The gauge goes to kernel; the handler's arm reaches the disk and brings back "A's data" (arm out: #8; data out: #9); Term note: *kernel mode*. |
| 9 | "When the OS is done, a return-from-trap drops back to user mode, right where the application left off." | Return line with "return-from-trap" (stay → hand-off); the data crosses back to A and fades; the gauge returns to user; Term note: *return-from-trap*. |
| 10 | "So programs ask permission, and the OS does the dangerous stuff?" | Student curious. |
| 11 | "Exactly. Remember that dashed line. We'll cross it a lot." | Professor happy; the boundary pulses twice; tag "→ Ep. 06" (stays → hand-off). |

**Element ledger:**
| Element | In (row) | Out (row / scene) | Exit |
|---|---|---|---|
| Process A, disk | #1 | S21 #1 | `FadeOut` / disk `ReplacementTransform`s into S21's disk |
| Grab arm, "someone else's" file | #2 | #3 | `FadeOut` |
| User/kernel boundary + zones + labels | #3 | S21 #1 | `FadeOut` |
| `f()` box + "procedure call" | #4 | S21 #1 | `FadeOut` |
| Call/return arcs | #4 | #5 | `FadeOut` |
| Privilege gauge | #5 | S21 #1 | `FadeOut` |
| User-mode arm | #6 | #6 | retracts, removed |
| Trap handler, trap path + label, return line + label, "→ Ep. 06" tag | #7, #9, #11 | S21 #1 | `FadeOut` |
| Trap dot | #7 | #7 | `FadeOut` |
| Handler arm, "A's data" | #8 | #8 / #9 | retracts / `FadeOut` |

**Characters:** corner mode; Student (curious), Professor (happy).
**Ends with:** corner mode (Student curious, Professor happy); badge; era ribbon at "Atlas"; boundary, A, handler, disk, gauge (user), `f()` box, trap and return lines with labels, "→ Ep. 06"; docked term faded.

### S21 — Multiprogramming and UNIX   (beats: B10, paragraph 4) · ~0:35
**Purpose:** history, part 2: multiprogramming, protection, UNIX.
**Starts with:** S20 end state.
**Bridge:** "We'll cross it a lot." → "Next, cheaper minicomputers brought multiprogramming."
**Layout:** a minicomputer with a CPU and processes A–C at the left, memory regions with walls; UNIX title, subtitle and a pipeline at the right.

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "Next, cheaper minicomputers brought multiprogramming." | S20's picture `FadeOut`s; the disk moves into place; the era marker moves to "minicomputers / UNIX"; the minicomputer and CPU fade in (stay → hand-off); processes A–C hop in (stay → hand-off); Term note: *multiprogramming*. |
| 2 | "Load several jobs, and switch between them rapidly, especially while one waits for slow I/O." | A runs, sends a request to the disk (out: #2) and blocks; B takes the CPU and runs. |
| 3 | "That made memory protection and concurrency critical." | Memory regions, then walls between them (stay → hand-off); a concurrency spark (out: #3); Term note: *memory protection*. |
| 4 | "This era also gave us UNIX, from Ken Thompson and Dennis Ritchie at Bell Labs." | "UNIX" writes, the credit line fades in (stay → hand-off). |
| 5 | "It was simple and powerful, built from small programs chained with pipes," | The pipeline `grep … | wc -l` fades in (stays → hand-off); a data dot runs through the pipe; output "3" (stays → hand-off); Term note: *pipes*. |
| 6 | "and written in the new C language." | A "C" badge next to UNIX (stays → hand-off). |

**Element ledger:**
| Element | In (row) | Out (row / scene) | Exit |
|---|---|---|---|
| Minicomputer, CPU, processes A–C, disk | #1 | S22 #1 | `FadeOut` |
| Disk request | #2 | #2 | `FadeOut` |
| Memory regions + walls | #3 | S22 #1 | `FadeOut` |
| Spark | #3 | #3 | fades by itself |
| UNIX + credit, pipeline, output "3", C badge | #4–#6 | S22 #1 | `FadeOut` |

**Characters:** corner mode; Student (curious), Professor (happy).
**Ends with:** corner mode; badge; era ribbon at "minicomputers / UNIX"; the minicomputer picture (B running) with memory walls; UNIX, credit, pipeline, "3", C badge; docked term faded.

### S22 — The PC detour and today   (beats: B10, paragraph 5) · ~0:35
**Purpose:** history, part 3: PCs went backwards, then the old lessons returned.
**Starts with:** S21 end state.
**Bridge:** continues the timeline: "Then the personal computer."
**Layout:** a PC (Computer character) at center-left; memory regions; later a laptop, desktop, server rack and phone in a row.

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "Then the personal computer." | S21's picture `FadeOut`s; the era marker moves to "PCs"; the PC rises in (stays → hand-off); Term note: *personal computer*. |
| 2 | "At first it was a great leap backwards." | The era marker skids backwards, wobbles and returns. |
| 3 | "Early systems like DOS had no memory protection," | Memory regions without walls (out: #7) and a red process trampling them (out: #4); the PC shows an error. |
| 4 | "and early Mac OS let one stuck program freeze the entire machine." | The red process `FadeOut`s; a small CPU with a stuck process and a spinning loop arrow; a freeze veil (all removed at the end of the row); the PC goes overwhelmed, then idle. |
| 5 | "Eventually the old lessons returned. macOS has UNIX at its core. Windows NT adopted the great ideas." | The era marker moves to "today"; the PC shrinks to the left; a laptop and a desktop with tags (out: #7); memory walls return (out: #7). |
| 6 | "Linux, started by Linus Torvalds, runs most of the internet and Android." | A server rack (out: #7), a phone (stays → hand-off) and the Linux label (out: #7). |
| 7 | "Your phone runs an OS far closer to a 1970s minicomputer's than to an early PC's." | Laptop, desktop, rack, Linux, regions and walls `FadeOut`; the phone moves to the middle with a minicomputer beside it (stays → hand-off); "≈" between phone and minicomputer, "≠" between PC and phone (stay → hand-off). |

**Element ledger:**
| Element | In (row) | Out (row / scene) | Exit |
|---|---|---|---|
| PC | #1 | S23 #1 | `FadeOut` |
| Memory regions | #3 | #7 | `FadeOut` |
| Red process | #3 | #4 | `FadeOut` |
| Stuck CPU, loop, freeze veil | #4 | #4 | removed |
| Laptop, desktop + tags, walls, rack, Linux label | #5–#6 | #7 | `FadeOut` |
| Phone, minicomputer, "≈", "≠" | #6–#7 | S23 #1 | `FadeOut` |

**Characters:** corner mode; Student (curious), Professor (happy); the PC (idle → error → overwhelmed → idle).
**Ends with:** corner mode; badge; era ribbon at "today"; PC, phone, minicomputer, "≈" and "≠"; docked term faded.

### S23 — The map   (beats: B11) · ~0:50
**Purpose:** recap: the system stack with the three pieces attached.
**Starts with:** S22 end state.
**Bridge:** "So, an operating system is the software that makes a computer easy to use, correctly and efficiently." pulls the history back to the definition.
**Layout:** the system stack at the bottom; the three piece cards above it with small thumbnails; goals and the user/kernel line added later.

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "So, an operating system is the software that makes a computer easy to use, correctly and efficiently." | Everything from S22 (era ribbon included) `FadeOut`s; the docked term clears; the hardware row rises in (stays → hand-off). |
| 2 | "Here's our map." | The OS band + label slide in; processes drop into the programs row (stay → hand-off). |
| 3 | "Virtualization: one physical CPU and one memory become many virtual ones." | Card 1 drops in (stays → hand-off); a virtual CPU and memory appear on top of the real ones (out: #3, `FadeOut`). |
| 4 | "Concurrency: doing many things at once, correctly." | Card 2 drops in (stays → hand-off). |
| 5 | "Persistence: data that survives power loss and crashes." | Card 3 drops in (stays → hand-off). |
| 6 | "Along the way: abstraction, performance, protection and reliability, and the user/kernel line that makes protection possible." | Four mini goal badges rise (stay → hand-off); the user/kernel line draws across the stack (stays → hand-off) and `Indicate`s. |
| 7 | "We won't go deep into networking or graphics." | An "out of scope" tag slides in and dims to 30% (stays → hand-off). |
| 8 | "We'll touch on security where the OS must protect programs and files." | A security badge (stays → hand-off). |
| 9 | "But the three pieces are the core." | The three cards `Indicate`. |

**Element ledger:**
| Element | In (row) | Out (row / scene) | Exit |
|---|---|---|---|
| Stack (hardware, band, label), processes | #1–#2 | S24 #1 | `FadeOut` |
| Virtualization card | #3 | stays → S24 (it becomes the center card) | — |
| Concurrency, Persistence cards | #4–#5 | S24 #1 | `FadeOut` |
| Virtual CPU + memory | #3 | #3 | `FadeOut` |
| Mini goals, user/kernel line, out-of-scope tag, security badge | #6–#8 | S24 #1 | `FadeOut` |

**Characters:** corner mode; Student (curious), Professor (happy).
**Ends with:** corner mode; badge; the full map (stack, processes, three cards, goals, user/kernel line, out-of-scope tag, security badge); no docked term.

### S24 — Into virtualization   (beats: B12) · ~0:45
**Purpose:** teaser for episode 04: the CPU and the process.
**Starts with:** S23 end state.
**Bridge:** "But the three pieces are the core." → "And so we reach the first of our three pieces: virtualization."
**Layout:** the Virtualization card moves to the center and becomes a frame; the peach, then a CPU with process A, inside it.

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "And so we reach the first of our three pieces: virtualization." | Everything but the Virtualization card `FadeOut`s; its icons `FadeOut`; the card grows into a center frame (stays → end card); badge turns `VIRT`; hosts glide to dialogue mode; Professor happy. |
| 2 | "The peach thing! Tell me more. How does it actually work?" | Student excited; the peach pops into the frame (out: #4). |
| 3 | "In time, young student, in good time." | Professor thinking. |
| 4 | "We'll start with the most basic illusion of all: the CPU." | The peach becomes a CPU (stays → end card). |
| 5 | "And the thing the OS creates to pull it off: the process." | Process A pops onto the CPU and starts running (stays → end card); Term note: *process*. |
| 6 | "I'm a little worried you're going to start talking about peaches again." | Student sad; a peach peeks in from the bottom edge (out: #7). |
| 7 | "Don't worry too much. I don't even like peaches." | Professor happy; the peach rolls away off the right edge. |
| 8 | (end card) | The frame fills `VIRT` and grows over the whole screen (everything else removed under it), fades, and "Next: 04 · The Process" fades in; hold 2 s. |

**Element ledger:**
| Element | In (row) | Out (row / scene) | Exit |
|---|---|---|---|
| Virtualization frame | #1 | #8 | covered by the fill |
| Peach | #2 | #4 | `ReplacementTransform` into the CPU |
| CPU + process A | #4–#5 | #8 | covered by the fill |
| Peeking peach | #6 | #7 | rolls off-screen |
| Fill | #8 | #8 | `FadeOut` |
| End card | #8 | episode end | — |

**Characters:** corner mode → dialogue mode in #1; Student (curious → excited → sad), Professor (happy → thinking → happy). Both removed under the fill in #8.
**Ends with:** the end card "Next: 04 · The Process" on BG (episode end).

## New assets needed
These are in addition to the episode 04 list (CPU, Memory, Disk, Timeline, Queue, cards, term
highlight, section badge, illusion split, `hop_to`, icons), which this episode needs too. Build
them in `ostep_lib/props/` unless noted.

- **Style constant `INTRO`**: an accent for intro/overview episodes. There is none in the bible yet. Suggestion: `TEXT`-ish warm white `#E8E2D0`. The book's site uses yellow for Intro, but yellow is `CPU_COLOR`.
- **`SystemStack`**: hardware row (CPU, Memory, Disk) + OS band + programs row, with methods to light up a resource, insert virtual copies above the band, and route request lines through the band (S05, S06, S17, S23).
- **`Peach`**: the peach mobject (see the assignments table); reused in episode 04.
- **`Terminal`**: rounded console with a prompt; `.type(cmd)` and `.print(line)` animations, auto-scroll, and an optional CPU-count glyph in the corner.
- **`MemoryStrip`**: a *horizontal* memory array with hex addresses, `.read(addr)`, `.write(addr, value)` animations, and cell coloring (S11, S12). A variant of `Memory`.
- **`MappingArrows`**: virtual cell → physical cell curved arrows across a horizontal illusion split (S12). This makes `IllusionSplit` support an `orientation="horizontal"` option.
- **`InterleavingDemo(steps)`**: shared cell + two thread lanes + per-thread register boxes; plays a list of `(thread, op)` steps (load/add/store) (S14). It will be reused in episode 26.
- **`UserKernelBoundary`**: the dashed line + tinted zones + labels, with a `cross()` animation (S20). This is the bible's prop, made real here. Plus a small **`PrivilegeGauge`** (USER/KERNEL).
- **`EraRibbon(eras)`**: a horizontal history ribbon with a sliding marker (S19–S22).
- **Icons:** book, code-editor glyph, punch-card stack, mainframe cabinet, minicomputer, generic humanoid operator, server rack, phone, laptop/desktop outlines, power switch, SSD, journal notebook, copy-on-write pages, sticky note, padlock, leaf, stopwatch, ECG line, wish-list scroll, pipe glyph, campaign-poster frame, file icon, spotlight (shared with episode 04). All primitives; **no brand logos**.
- **Thread stand-in:** for now, `Process` scaled ×0.65 with "T1"/"T2" labels. If you want a proper `Thread` character, it should be added to `ostep_lib/characters` (see Open questions).
- **Bible update:** add `SystemStack`, `Terminal`, `Peach` and `EraRibbon` to the props table (§6), and `INTRO` to the palette (§5).

## Open questions
- **Intro accent color:** OK with a warm off-white (`#E8E2D0`) for overview episodes, or do you prefer another color?
- **Thread character:** create a dedicated `Thread` character now (e.g. a mini blob that is visibly "inside" a parent process), or keep the scaled-Process stand-in until episode 26?
- **On-screen credit:** S01 shows the authors and "free at ostep.org" under the title. Is that the credit format you want for every episode (e.g. also in the end card)?
- **Real names:** the narration names Feynman, Thompson & Ritchie, and Torvalds, as text only. No likenesses are drawn, and no logos. OK?
- **S06 "MASTER CONTROL PROGRAM" gag:** it's a nod to the book's *Tron* footnote. Keep it, or too silly?
- **History scenes (S19–S22, ~2:25):** these are the most "illustrative" and least mechanism-driven. If we need to cut time, S22 can shrink to ~0:15.
