# 18 — Paging: Introduction · Scene breakdown
> Script: Ostep/Scripts/18-vm-paging.md · Scenes: 17 · Est. duration: ~13:40

## Visual overview
- **Core visual: the paging world** (Figures 18.1–18.4). Left, process A's tiny 64-byte address space as
  four numbered **pages** (coral). Right, a 128-byte physical memory of eight numbered **frames** (blue
  frames, frame 0 = OS, free frames hatched). Pages fly into frames; the arrows collapse into the
  **page table** (VPN → PFN). From S06 on, every translation is a **bit chip**: the virtual address
  as six bit cells with braces "VPN | offset"; the VPN bits drop into the page table, the PFN bits come
  out, the offset bits fall straight through. The mechanism *moves*.
- **The page table grows with the story**: 4 rows VPN → PFN (S05) → 8 rows with valid + protection
  (S09) → plus present / dirty / reference columns (S10) → the real x86 PTE bar (S11).
- **Cost made visible**: the 4 MB tower (S08), two arrows per load (S12), the live memory trace with
  page-table ticks in their own strip (S14).
- **Key terms (Term unveil): *paging* (S01), *page table* (S05), *virtual page number* (S06).**
  Term notes: *page* (S03), *page frame* (S03), *physical frame number* (S07), *page-table entry* (S08),
  *linear page table* (S09), *valid bit* (S09), *protection bits* (S09), *present bit* (S10), *dirty bit* (S10),
  *reference bit* (S10), *page-table base register* (S12), *memory trace* (S14). (*Address translation*,
  *free list*, *MMU* were taught in 15: spoken only.)
- **Crux:** S02, read aloud, docks at y = 3.0, stays to S16 #1.

### Persistent assignments
| Thing | Look / place |
|---|---|
| Process A | coral (`PROCESS_COLORS[0]`): its pages, its page table header, its frames. |
| Process B | mint (`PROCESS_COLORS[1]`), only in S05 (its own page table). |
| Section badge | `SectionBadge("18 · Paging", VIRT)` (−6.6, 3.6), S01 → S17 #4. |
| Hosts | dialogue mode in S01 and S17; corner mode S02–S16. |
| AS4 | `PagedAddressSpace(n_pages=4, page_bytes=16, color=coral)`, page 1.6 × 0.7, at (−3.2, 0.2): pages labelled "page 0…3" inside, byte addresses 0/16/32/48/64 on the left (mono 16). |
| PHYS8 | `PagedPhysMem(n_frames=8, frame_bytes=16)`, frame 1.9 × 0.42, at (2.6, 0.3) (y −1.38…1.98): addresses 0…128 on the left (mono 14), "frame k" on the right (15, `DIM`). Frame 0 `KERNEL_COLOR` "OS"; free frames hatched. A placed page = coral fill, text "page k". |
| Placement | VP0 → frame 3, VP1 → 7, VP2 → 5, VP3 → 2 (Figure 18.2). Free: 1, 4, 6. |
| Page table (A) | `PageTable(rows=[(0,3),(1,7),(2,5),(3,2)], color=coral)`: header "VPN | PFN", rows 0.45 high, 1.8 wide. |
| VA chip | `BitChip("010101", split=2, labels=("VPN","offset"))`: six bit cells 0.45 wide; VPN cells coral-tinted, offset cells grey-tinted; braces with labels above. |
| PA chip | `BitChip("1110101", split=3, labels=("PFN","offset"), kind="physical", label_side=DOWN)`: PFN cells blue-tinted. |

- Props used: CruxCard, TermHighlight, SectionBadge, `host_pair`/`host_mode_anims`; p15 `MMU`, `AddressChip`;
  `CPU`, `Disk`, `CacheCPU` (p10), `CodeWalker` (p05), `KernelToken` (p06), `bolt_glyph` (p05), `hatch_rect`, `IllusionSplit`, `Process`;
  **new (owner 18):** `PagedAddressSpace`, `PagedPhysMem`, `PageTable`, `BitChip`, `FreeFrameList`, `X86PTE`, `MemoryTracePlot`.

## Scenes

### S01 — Holes everywhere   (beats: B01) · ~0:50
**Purpose:** variable-sized pieces leave variable-sized holes; fixed-size pieces don't. Name: **paging**.
**Starts with:** empty (cut from 17's end card).
**Layout:** dialogue mode (content above y = 0.3). A horizontal 64KB memory strip 8.0 × 0.8 at (0, 1.2) (0.125 units per KB):
OS 8KB (`KERNEL_COLOR`), hole 4KB, A 10KB (coral), hole 6KB, B 12KB (mint), hole 3KB, C 14KB (gold), hole 7KB; holes hatched.
"64 KB physical memory" label (18, `DIM`) under the strip at (0, 0.6). A "15 KB" request block (1.875 × 0.6, `USER_COLOR` outline) at (0, 2.15).

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "I've got a problem. After segmentation, my physical memory looks like Swiss cheese." | Badge `Write`s, hosts `FadeIn` in dialogue mode (stay → hand-off). Student → frustrated. Strip + label `FadeIn` (out: #5). |
| 2 | "Twenty kilobytes free in total, in little holes, and a request for fifteen still fails." | The four holes pulse in turn, each with a tiny size tag above it ("4", "6", "3", "7", font 16) (tags out: #3). The request block `FadeIn` above (out: #3), hops over each hole and bounces (small red flash on each). |
| 3 | "That's fragmentation, and it comes from one choice: chopping memory into pieces of *different* sizes. Variable-sized pieces leave variable-sized holes." | Professor → explaining. Size tags and the request block `FadeOut`. The segments' widths `Indicate` one by one. |
| 4 | "Is there another choice?" | Student → curious. |
| 5 | "The other classic one. They say the OS solves almost every space problem in one of two ways. Variable-sized pieces, like segments. Or *fixed-sized* pieces. Every piece the same size, so every hole is exactly the size of a piece." | Professor → happy. The strip `Transform`s into a grid strip of eight equal 8KB slots (same place): slots 0 OS, 2, 3, 5, 7 filled (coral/mint/gold), slots 1, 4, 6 hatched (out: #6). One equal-size block (coral) drops from (0, 2.15) cleanly into slot 4 (out: #6). Label stays. |
| 6 | "In virtual memory, that second idea is called paging. It goes back to an early and important machine, the Atlas, from the early nineteen-sixties." | Term unveil: *paging* (on "paging"). Then grid strip, block and label `FadeOut`. |

**Element ledger:**
| Element | In | Out | Exit |
|---|---|---|---|
| Badge, hosts | #1 | stays → hand-off | — |
| Variable strip | #1 | #5 | `Transform` into grid strip |
| Strip label | #1 | #6 | `FadeOut` |
| Hole size tags | #2 | #3 | `FadeOut` |
| Request block | #2 | #3 | `FadeOut` |
| Grid strip | #5 | #6 | `FadeOut` |
| Dropped block | #5 | #6 | `FadeOut` |
| Docked term "paging" | #6 | + 2 s | fades by itself |

**Characters:** Student frustrated → curious; Professor explaining → happy.
**Bridge:** cold open after 17; the Student opens on the leftover problem of segmentation ("After segmentation…").
**Ends with:** badge; hosts in dialogue mode (Student curious, Professor happy); empty center.
**Implementation notes:** Strip as `VGroup` of rectangles built from a size list; the grid strip is a second list (8 × 8KB). Use `hop_to` for the request's hops.

### S02 — The Crux   (beats: B02) · ~0:35
**Purpose:** the crux: paging without segmentation's problems, with low space and time overhead.
**Starts with:** badge; hosts in dialogue mode (Student curious, Professor happy); empty center.
**Layout:** hosts glide to corner mode. Crux card (width 10) at (0, 0.4). Two small tags under the card at y = −1.3: stopwatch "time" (x = 1.2), stacked-blocks "space" (x = −1.2).

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "So here's what we need to figure out: How can we virtualize memory with pages, so as to avoid the problems of segmentation?" | Hosts glide to corner mode (Student curious, Professor explaining). The card writes (`say_crux`, question). |
| 2 | "What are the basic techniques? How do we make those techniques work well, with minimal space and time overheads?" | Subtitle fades in. |
| 3 | "Keep an eye on those last words, space and time. We'll pay for both before the episode is over." | The card docks to the strip (stays → hand-off). "space" and "time" tags `FadeIn` under where the card was, pulse once, `FadeOut` (in-and-out). Professor → worried. |

**Element ledger:**
| Element | In | Out | Exit |
|---|---|---|---|
| Crux card → strip | #1 | stays → hand-off (out S16 #1) | — |
| "space"/"time" tags | #3 | #3 | `FadeOut` |

**Characters:** Student curious; Professor happy → explaining → worried.
**Bridge:** "that second idea is called paging" → "So here's what we need to figure out".
**Ends with:** badge; crux strip "How can we virtualize memory with pages, so as to avoid the problems of segmentation?"; hosts in corner mode (Student curious, Professor worried); empty center.
**Implementation notes:** card question = first sentence of the book's crux; subtitle = "What are the basic techniques? How do we make those techniques work well, with minimal space and time overheads?" (both read verbatim). `say_crux` lead-in overridden to "So here's what we need to figure out:".

### S03 — Pages and frames   (beats: B03) · ~0:55
**Purpose:** a 64-byte address space in four 16-byte pages; a 128-byte memory in eight 16-byte frames.
**Starts with:** badge; crux strip; hosts in corner mode (Student curious, Professor worried); empty center.
**Layout:** AS4 at (−3.2, 0.2) with a "64-byte address space" caption (18, `DIM`) under it at (−3.2, −1.55). PHYS8 at (2.6, 0.3) with "128-byte physical memory" caption under it at (2.6, −1.7). Footnote bubble: a tennis-court rectangle (green) and a large blob "Europe" outline, in the center gap at (−0.3, 0.6).

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "Let's start tiny, as the book does. Here's an address space of only sixty-four bytes." | Professor → explaining. AS4 outline (one coral box, no dividers yet) + addresses 0 and 64 `FadeIn` (stays → hand-off); caption `FadeIn` (out: #6). |
| 2 | "Cut it into four equal pieces of sixteen bytes. Each piece is a page: virtual pages zero, one, two and three." | Three divider lines `Create` top to bottom, addresses 16/32/48 appear; "page 0…3" labels write in. Term note: *page* (on "page"). |
| 3 | "Sixty-four *bytes*? My phone has more than that in a single emoji." | Student → surprised. |
| 4 | "Real address spaces are thirty-two or sixty-four bits. If a thirty-two-bit address space were a tennis court, a sixty-four-bit one would be the size of Europe. Tiny examples are easier to digest." | Professor → happy. Small tennis court (0.5 × 0.25, green, label "32-bit", 14) `FadeIn` in the gap, then a large wobbly outline "64-bit" (≈ 2.2 wide) grows around it (both out: #5). |
| 5 | "Physical memory gets the same treatment. Here it is a hundred and twenty-eight bytes, also ridiculously small," | Court + outline `FadeOut`. PHYS8 frame outline + addresses 0/128 `FadeIn` (stays → hand-off); caption `FadeIn` (out: #6). |
| 6 | "cut into eight slots of sixteen bytes. Each slot is a page frame, and each frame can hold exactly one virtual page." | Frame dividers `Create`, addresses 16…112 and "frame 0…7" labels appear; frame 0 fills `KERNEL_COLOR` "OS", frames 1–7 hatched. Term note: *page frame*. A ghost of page 2 slides to frame 4 to show it fits exactly, then `FadeOut` (in-and-out). Both captions `FadeOut`. |

**Element ledger:**
| Element | In | Out | Exit |
|---|---|---|---|
| AS4 (outline, dividers, labels, addresses) | #1–#2 | stays → hand-off (out S05 #6) | — |
| AS4 caption | #1 | #6 | `FadeOut` |
| Tennis court + Europe outline | #4 | #5 | `FadeOut` |
| PHYS8 | #5–#6 | stays → hand-off | — |
| PHYS8 caption | #5 | #6 | `FadeOut` |
| Ghost page | #6 | #6 | `FadeOut` |
| Docked terms "page", "page frame" | #2, #6 | + 2 s | fade by themselves |

**Characters:** Student curious → surprised; Professor worried → explaining → happy.
**Bridge:** "We'll pay for both before the episode is over" → "Let's start tiny, as the book does."
**Ends with:** badge; crux strip; hosts in corner mode (Student surprised, Professor happy); AS4 at (−3.2, 0.2) (pages 0–3, empty of placement); PHYS8 at (2.6, 0.3) (frame 0 OS, frames 1–7 hatched free).
**Implementation notes:** Figures 18.1 and 18.2. Build AS4 and PHYS8 complete, then reveal in parts (`ax.outline`, `ax.dividers`, …).

### S04 — Placing the pages   (beats: B04) · ~1:00
**Purpose:** the OS grabs four frames off the free list; pages land scrambled; simplicity and flexibility.
**Starts with:** badge; crux strip; hosts in corner mode (Student surprised, Professor happy); AS4 at (−3.2, 0.2) (pages 0–3, empty of placement); PHYS8 at (2.6, 0.3) (frame 0 OS, frames 1–7 hatched free).
**Layout:** `FreeFrameList([1,2,3,4,5,6,7])` (title "free list", chips 0.42 wide) centered at (−0.3, −1.9). Advantage tags (font 22) in the gap at (−0.3, 1.2) "simplicity" and (−0.3, 0.4) "flexibility".

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "Now the OS places the process. Frame zero is reserved for the OS itself." | Frame 0 `Indicate`s. |
| 2 | "The OS needs four free frames, and finding them is easy: it keeps a free list of all free frames, and grabs the first four off it." | The free list `FadeIn` (out: #7); four chips (2, 3, 5, 7) lift and glow. |
| 3 | "Virtual page zero goes to frame three. Page one to frame seven. Page two to frame five. Page three to frame two." | For each pair: a coral copy of the page flies (`PagedPhysMem.place`) from AS4 into its frame (3, 7, 5, 2); the matching chip `FadeOut`s from the list; frame text "page k". (Four chips are consumed: the list shows 1, 4, 6 at the end, chips re-pack.) |
| 4 | "Frames one, four and six stay free." | Frames 1, 4, 6 pulse (hatches brighten). |
| 5 | "And they're all scrambled! Page one is way down at the bottom." | Student → excited. Frame 7 `Indicate`s. |
| 6 | "Doesn't matter. Any page fits in any frame. That's the first advantage: simplicity of free-space management. No hunting for a hole that's big enough. Every hole is big enough." | Professor → proud. "simplicity" tag `FadeIn` (out: #8). |
| 7 | "The second advantage is flexibility." | Free list `FadeOut`. "flexibility" tag `FadeIn` (out: #8). |
| 8 | "Paging makes no assumptions about how the process uses its address space, like which way the heap and stack grow. Each page is placed on its own." | The four placed frames pulse one by one. Tags `FadeOut`. |

**Element ledger:**
| Element | In | Out | Exit |
|---|---|---|---|
| AS4, PHYS8 | S03 | stays → hand-off | — |
| Placed page tiles (in frames 3, 7, 5, 2) | #3 | stays → hand-off (part of PHYS8) | — |
| Free list | #2 | #7 | `FadeOut` (consumed chips leave in #3) |
| "simplicity", "flexibility" tags | #6, #7 | #8 | `FadeOut` |

**Characters:** Student surprised → excited; Professor happy → proud.
**Bridge:** "each frame can hold exactly one virtual page" → "Now the OS places the process."
**Ends with:** badge; crux strip; hosts in corner mode (Student excited, Professor proud); AS4 at (−3.2, 0.2); PHYS8 at (2.6, 0.3) with page 0 in frame 3, page 1 in 7, page 2 in 5, page 3 in 2 (coral), frames 1, 4, 6 free, frame 0 OS.
**Implementation notes:** Figure 18.2. "free list" is a callback term (15): spoken only.

### S05 — The page table   (beats: B05) · ~1:00
**Purpose:** the OS records where each page went in a per-process page table.
**Starts with:** badge; crux strip; hosts in corner mode (Student excited, Professor proud); AS4 at (−3.2, 0.2); PHYS8 at (2.6, 0.3) with page 0 in frame 3, page 1 in 7, page 2 in 5, page 3 in 2 (coral), frames 1, 4, 6 free, frame 0 OS.
**Layout:** mapping arrows from each page's right edge to its frame's left edge (coral, thin). Page table (A) appears at (−0.3, 0.3); later it moves to (−3.4, 0.0) as AS4 leaves. B's table (mint, rows (0,1),(1,4),(2,6), header "B") at (−0.6, 0.3).

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "But if the pages are scrambled, how does anybody find them again?" | Student → confused. Four mapping arrows `Create` page → frame (out: #2). |
| 2 | "The OS writes it down. For each process it keeps a data structure called a page table." | The arrows `ReplacementTransform` into the page table (A) at (−0.3, 0.3) (stays → hand-off). Term unveil: *page table* (on "page table"). |
| 3 | "Its job is to store address translations: for every virtual page, where in physical memory it lives. For our process, four entries. Page zero, frame three. Page one, frame seven. Page two, frame five. Page three, frame two." | Professor → explaining. Rows highlight in turn (`PageTable.highlight_row`), each with its page in AS4 and its frame in PHYS8 `Indicate`d together. |
| 4 | "Notice: it's a *per-process* table. If another process ran, the OS would keep a different page table for it," | AS4 `FadeOut`; the page table (A) slides to (−3.4, 0.0). B's table `FadeIn` at (−0.6, 0.3) (out: #6). |
| 5 | "because its virtual pages map to different frames." | B's three rows highlight in turn; mint tiles "B0/B1/B2" fill frames 1, 4, 6 (out: #6). |
| 6 | "There is one exception we'll touch on later, the inverted page table, but for now: one process, one table." | Small tag "inverted page table → Ep. 20" (`ep_tag`) `FadeIn` under B's table then `FadeOut` with it. B's table and B's tiles `FadeOut` (frames 1, 4, 6 hatched again). |

**Element ledger:**
| Element | In | Out | Exit |
|---|---|---|---|
| AS4 | S03 | #4 | `FadeOut` |
| Mapping arrows | #1 | #2 | `ReplacementTransform` into the table |
| Page table (A) | #2 | stays → hand-off | — |
| B's table | #4 | #6 | `FadeOut` |
| B's tiles in frames 1, 4, 6 | #5 | #6 | `FadeOut` |
| `ep_tag` | #6 | #6 | `FadeOut` |

**Characters:** Student excited → confused; Professor proud → explaining.
**Bridge:** "Each page is placed on its own" → "But if the pages are scrambled, how does anybody find them again?"
**Ends with:** badge; crux strip; hosts in corner mode (Student confused, Professor explaining); page table (A) at (−3.4, 0.0); PHYS8 at (2.6, 0.3) with A's pages in frames 3, 7, 5, 2, frames 1, 4, 6 free, frame 0 OS.
**Implementation notes:** the unveil veils the scene; land it right after the arrows have become the table.

### S06 — Splitting the address   (beats: B06) · ~1:00
**Purpose:** a virtual address = VPN | offset (2 + 4 bits).
**Starts with:** badge; crux strip; hosts in corner mode (Student confused, Professor explaining); page table (A) at (−3.4, 0.0); PHYS8 at (2.6, 0.3) with A's pages in frames 3, 7, 5, 2, frames 1, 4, 6 free, frame 0 OS.
**Layout:** instruction line `movl <virtual address>, %eax` (mono 22) at (−0.6, 1.95). VA chip at (−0.6, 1.25) (cells y 1.03…1.48; braces + labels above, up to y ≈ 2.1, after the instruction line leaves). Bit names "Va5 … Va0" inside the cells (mono 16). Math aside "2⁶ = 64" (`MathTex`, 30) at (−0.6, 0.2).

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "Now let's translate. Our process runs one instruction: load from some virtual address into the register eax." | The instruction line `Write`s (out: #3). |
| 2 | "We only look at that explicit load, not at the instruction fetch." | `<virtual address>` in the line `Indicate`s. |
| 3 | "First, we split the virtual address in two. The address space is sixty-four bytes, and two to the six is sixty-four, so a virtual address has six bits." | The `<virtual address>` part flies down and becomes the VA chip with "Va5…Va0" (stays → hand-off); the rest of the instruction line `FadeOut`. "2⁶ = 64" writes (out: #5). |
| 4 | "With four pages, the top two bits pick the page: that's the virtual page number, or VPN." | The two left cells tint coral; brace + "VPN" grow above them. Term unveil: *virtual page number* (on "virtual page number"). |
| 5 | "The remaining four bits pick a byte inside the sixteen-byte page: that's the offset." | "2⁶ = 64" `FadeOut`. Brace + "offset" above the four right cells. Term note: *offset*. |
| 6 | "So the address is really two numbers glued together. Which page, and where in the page." | Student → curious. VPN cells pulse, then offset cells. |
| 7 | "Exactly. And only one of them needs translating." | Professor → happy. The VPN cells glow and a faint dashed arrow points from them toward the page table (out: #7, `FadeOut` after 1 s). |

**Element ledger:**
| Element | In | Out | Exit |
|---|---|---|---|
| Page table (A), PHYS8 | S05 | stays → hand-off | — |
| Instruction line | #1 | #3 | part flies into the chip; rest `FadeOut` |
| VA chip (bit names, braces) | #3–#5 | stays → hand-off | — |
| "2⁶ = 64" | #3 | #5 | `FadeOut` |
| Dashed arrow | #7 | #7 | `FadeOut` |
| Docked term "offset" | #5 | + 2 s | fades by itself |

**Characters:** Student confused → curious; Professor explaining → happy.
**Bridge:** "one process, one table" → "Now let's translate."
**Ends with:** badge; crux strip; hosts in corner mode (Student curious, Professor happy); page table (A) at (−3.4, 0.0); PHYS8 at (2.6, 0.3) (pages in frames 3, 7, 5, 2); VA chip "Va5…Va0" at (−0.6, 1.25) with braces VPN | offset above.
**Implementation notes:** "offset" note and the VPN unveil are two rows apart; the note waits until the unveil has docked and faded (≥ 2 s).

### S07 — Translating 21   (beats: B07) · ~1:15
**Purpose:** VA 21 = 01 | 0101 → page 1 → frame 7 = 111 → PA 1110101 = 117.
**Starts with:** badge; crux strip; hosts in corner mode (Student curious, Professor happy); page table (A) at (−3.4, 0.0); PHYS8 at (2.6, 0.3) (pages in frames 3, 7, 5, 2); VA chip "Va5…Va0" at (−0.6, 1.25) with braces VPN | offset above.
**Layout:** "21 =" (mono 24) left of the VA chip at (−2.4, 1.25). PA chip (7 cells) at (−0.6, −1.0), braces + "PFN"/"offset" below (to y ≈ −1.65). "= 117" (mono 24) under the PA chip at (−0.6, −1.95) (PHYS8's addresses start at x ≈ 1.2, so nothing goes to its right). Landing arrow from the PA chip's right end to frame 7, byte 5.

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "Let's say the load is from virtual address twenty-one." | "21 =" writes left of the chip (out: #8). |
| 2 | "In binary, twenty-one is zero-one-zero-one-zero-one." | The bit names cross-fade into 0 1 0 1 0 1 (`BitChip.set_bits`). |
| 3 | "The VPN is zero-one: page one. The offset is zero-one-zero-one: the fifth byte of the page." | VPN cells pulse, a tiny "= 1" under the VPN brace; offset cells pulse, "= 5" under the offset brace (both out: #8). |
| 4 | "With the VPN we index the page table. Page one lives in frame seven." | Copies of the two VPN bits fly left into the table's VPN column (`PageTable.lookup(1)`): an index arrow slides down to row 1, row 1 glows, the PFN cell "7" pulses. |
| 5 | "That number is the physical frame number, the PFN, sometimes called the physical page number. Seven in binary is one-one-one." | Term note: *physical frame number*. The "7" copy flies right and becomes three blue cells "1 1 1" at the PA chip's PFN position (PA chip PFN part, stays → hand-off); brace "PFN" below. |
| 6 | "Now the translation: replace the VPN with the PFN, and keep the offset exactly as it is." | The four offset bits drop straight down from the VA chip into the PA chip's offset cells (`BitChip.drop_offset_to`), brace "offset" below. |
| 7 | "One-one-one, zero-one-zero-one. That's one hundred and seventeen." | "= 117" writes under the PA chip (out: S08 #1). |
| 8 | "The offset just walks straight through?" | Student → surprised. "21 =", "= 1", "= 5" `FadeOut`. |
| 9 | "It tells us which byte *within* the page, and the page keeps its shape when it moves. Only the page number changes. And look: physical address one-seventeen is byte five of frame seven, exactly where page one lives." | Professor → explaining. Row 1 un-glows. A blue arrow from the PA chip lands on frame 7 at byte 5 (`PagedPhysMem.byte_point(7, 5)`), a thin tick marks the byte (arrow + tick out: S08 #1). |

**Element ledger:**
| Element | In | Out | Exit |
|---|---|---|---|
| Page table (A), PHYS8 | S06 | stays → hand-off | — |
| VA chip | S06 | stays → hand-off (out S08 #1) | — |
| "21 =", "= 1", "= 5" | #1, #3 | #8 | `FadeOut` |
| VPN bit copies | #4 | #4 | absorbed (`FadeOut` into the table's VPN cell) |
| PA chip (PFN + offset + braces) | #5–#6 | stays → hand-off (out S08 #1) | — |
| "= 117" | #7 | S08 #1 | `FadeOut` |
| Landing arrow + byte tick | #9 | S08 #1 | `FadeOut` |
| Docked term "physical frame number" | #5 | + 2 s | fades by itself |

**Characters:** Student curious → surprised; Professor happy → explaining.
**Bridge:** "only one of them needs translating" → "Let's say the load is from virtual address twenty-one."
**Ends with:** badge; crux strip; hosts in corner mode (Student surprised, Professor explaining); page table (A) at (−3.4, 0.0); PHYS8 at (2.6, 0.3) (pages in frames 3, 7, 5, 2); VA chip "010101" at (−0.6, 1.25); PA chip "1110101" at (−0.6, −1.0) with braces; "= 117" at (−0.6, −1.95); landing arrow to frame 7 byte 5 with its tick.
**Implementation notes:** Figure 18.3. The PA chip is built complete and revealed in two parts (PFN cells, then offset cells). The offset drop is a straight vertical move of copies.

### S08 — Where do page tables live?   (beats: B08) · ~1:20
**Purpose:** a linear table for 32-bit / 4KB pages is 4 MB per process; too big for the MMU, so it lives in memory (frame 0).
**Starts with:** badge; crux strip; hosts in corner mode (Student surprised, Professor explaining); page table (A) at (−3.4, 0.0); PHYS8 at (2.6, 0.3) (pages in frames 3, 7, 5, 2); VA chip "010101" at (−0.6, 1.25); PA chip "1110101" at (−0.6, −1.0) with braces; "= 117" at (−0.6, −1.95); landing arrow to frame 7 byte 5 with its tick.
**Layout:** the 32-bit address bar (two fields, 4.0 × 0.45: "VPN · 20 bits" coral | "offset · 12 bits" grey, widths 20:12) at (−0.6, 1.8), caption "32-bit address" (16, `DIM`) under it at (−0.6, 1.3). The tower: a thin coral column 0.7 wide at x = −1.6, from y −1.7 to 1.0, its lower rows drawn as entries and the rest a ruled texture fading upward; its label (16) right of it at (−0.2, 0.4) "≈ 1,000,000 PTEs", later "× 4 bytes = 4 MB". The ×100 group: five mini towers 0.25 wide in a row centered at (−0.9, −0.2), label "× 100 = 400 MB" (22) at (−0.9, −1.6). Mini MMU: p15 `MMU(show_bounds=False)` scaled 0.55 at (−0.6, 0.6). All center labels stay inside x ∈ [−2.4, 1.0] (the table's right edge is −2.5; PHYS8's address column starts at x ≈ 1.2).

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "Our tiny table had four entries. Real ones are a different story." | VA chip, PA chip, "= 117", landing arrow and tick `FadeOut`. The page table (A) `Indicate`s. |
| 2 | "Take a typical thirty-two-bit address space with four-kilobyte pages. The offset needs twelve bits, since four kilobytes is two to the twelve. That leaves twenty bits of VPN." | The 32-bit bar + caption `FadeIn` (bar out: #6; caption out: #3): the offset field fills first ("12 bits"), then the VPN field ("20 bits"). |
| 3 | "Twenty bits means two to the twenty translations: roughly a million, for *each* process." | Caption `FadeOut`. The tower grows upward (out: #6); "≈ 1,000,000 PTEs" label (out: #6). |
| 4 | "Each page-table entry, or PTE, needs about four bytes for the frame number plus some useful extras. A million times four bytes: four megabytes per page table." | Term note: *page-table entry*. One tower row is pulled out and enlarged beside it as a 4-cell "4 bytes" strip, then shrinks back (in-and-out). The label `Transform`s into "× 4 bytes = 4 MB". |
| 5 | "Per process?" | Student → surprised. |
| 6 | "Per process. Run a hundred processes and that's four hundred megabytes just for translations. And we won't even think about a sixty-four-bit address space. Too gruesome." | Professor → worried. The tower and its label `ReplacementTransform` into the five mini towers + "× 100 = 400 MB" (out: #7). The 32-bit bar `FadeOut`; a small "64-bit?" tag appears where it was, shivers and `FadeOut` (in-and-out). |
| 7 | "So page tables are far too big for special on-chip hardware in the MMU, the way base and bounds were." | Mini towers + label `FadeOut`. The mini MMU `FadeIn` (out: #8); a single tower copy slides toward it and bounces off, with a red flash on the box (tower copy `FadeOut` after the bounce). |
| 8 | "Instead, each process's page table lives in memory. For now, assume it sits in physical memory that the OS manages." | Mini MMU `FadeOut`. PHYS8 `Indicate`s. |
| 9 | "In our tiny example, the OS keeps the table in its own frame zero: three, seven, five, two." | The page table (A) shrinks and flies into frame 0 (`PagedPhysMem.store_table(0, table)`): frame 0's text becomes "page table: 3 7 5 2" (mono 14) (stays → hand-off). |

**Element ledger:**
| Element | In | Out | Exit |
|---|---|---|---|
| VA chip, PA chip, "= 117", landing arrow + tick | S06/S07 | #1 | `FadeOut` |
| 32-bit bar | #2 | #6 | `FadeOut` |
| Bar caption | #2 | #3 | `FadeOut` |
| Tower | #3 | #6 | `ReplacementTransform` into mini towers |
| Tower label | #3 | #6 | `ReplacementTransform` into the ×100 label |
| PTE zoom strip | #4 | #4 | shrinks back into the tower |
| Mini towers + "× 100 = 400 MB" | #6 | #7 | `FadeOut` |
| "64-bit?" tag | #6 | #6 | `FadeOut` |
| Mini MMU | #7 | #8 | `FadeOut` |
| Bouncing tower copy | #7 | #7 | `FadeOut` |
| Page table (A) | S05 | #9 | shrinks into frame 0 (becomes frame-0 text) |
| PHYS8 (frame 0 now "page table: 3 7 5 2") | S03 | stays → hand-off | — |
| Docked term "page-table entry" | #4 | + 2 s | fades by itself |

**Characters:** Student surprised; Professor explaining → worried.
**Bridge:** "exactly where page one lives" → "Our tiny table had four entries. Real ones are a different story."
**Ends with:** badge; crux strip; hosts in corner mode (Student surprised, Professor worried); PHYS8 at (2.6, 0.3): frame 0 holds "page table: 3 7 5 2" (`KERNEL_COLOR`), pages in frames 3, 7, 5, 2, frames 1, 4, 6 free.
**Implementation notes:** Figure 18.4. The tower is decorative: a `VGroup` of ~14 thin row lines over a coral rectangle, fading toward the top.

### S09 — Linear page table: valid and protection   (beats: B09) · ~1:15
**Purpose:** the page table is an array indexed by VPN; the valid bit makes a sparse address space cheap; protection bits trap illegal accesses.
**Starts with:** badge; crux strip; hosts in corner mode (Student surprised, Professor worried); PHYS8 at (2.6, 0.3): frame 0 holds "page table: 3 7 5 2" (`KERNEL_COLOR`), pages in frames 3, 7, 5, 2, frames 1, 4, 6 free.
**Layout:** AS8: `PagedAddressSpace(n_pages=8, color=coral, page_h=0.38, width=1.4, regions={0:"code",1:"heap",6:"stack",7:"stack"})` at (−4.3, 0.3), no byte addresses, page numbers on the left. Page table (A, 8 rows): `PageTable(rows=[(0,3),(1,7),(2,None)…(5,None),(6,5),(7,2)], columns=("VPN","PFN","valid","prot"), row_h=0.38)` centered at (−0.4, 0.1) (≈ 3.3 wide, y −1.6…1.8). OS token (`KernelToken`, scale 0.7) at (3.6, 0.1) for traps. The gap note "no frames" (16) goes under AS8 at (−4.3, −1.4).

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "So what exactly is in the table? The simplest form is a linear page table: just an array." | Frame 0's table text flies out and grows into a 4-row table (VPN | PFN) at (−0.4, 0.1) (`Transform`; becomes the 8-row table in #3). PHYS8 `FadeOut`. Term note: *linear page table*. |
| 2 | "The OS indexes it by the VPN, and finds the page-table entry with the frame number. We'll stick with this simple structure for now; better ones come in two episodes." | An index arrow on the left of the table steps to row 2, the PFN "5" pulses (`lookup(2)`); `ep_tag("→ Ep. 20")` blinks under the table (in-and-out). |
| 3 | "Each PTE also carries a few bits. The first is the valid bit. Remember the address space from episode thirteen: code and heap at one end, stack at the other, and a big unused gap in the middle." | AS8 `FadeIn` at left (out: S10 #1). The table `Transform`s into the 8-row table with "valid" and "prot" columns (stays → hand-off); valid = 1 for rows 0, 1, 6, 7. Term note: *valid bit* (on "valid bit"). |
| 4 | "Those unused pages are marked *invalid*." | AS8 pages 2–5 hatch; rows 2–5 flip valid → 0, PFN "–", rows grey out. |
| 5 | "If the process touches one, the hardware traps to the OS, which will likely terminate it." | The OS token `FadeIn` (out: #9). A coral chip "page 3" leaves AS8 page 3, hits row 3 (red flash) and a `bolt_glyph` zaps to the OS token (bolt `FadeOut` after). |
| 6 | "And an invalid page doesn't need a frame at all!" | Student → excited. Rows 2–5's PFN cells `Indicate` (empty). |
| 7 | "Right. That's how paging supports a sparse address space: mark the gap invalid, and save a great deal of memory." | Professor → proud. A brace on the left of AS8's gap and "no frames" under AS8 (out: #8). |
| 8 | "Next, protection bits: can this page be read, written, or executed?" | Brace + label `FadeOut`. The "prot" column fills: row 0 "r-x", rows 1, 6, 7 "rw-". Term note: *protection bits*. |
| 9 | "Access a page in a way they don't allow, and that's a trap to the OS too." | A chip "write page 0" hits row 0's "r-x" cell (red flash), bolt to the OS token. Then the OS token `FadeOut`. |

**Element ledger:**
| Element | In | Out | Exit |
|---|---|---|---|
| PHYS8 | S03 | #1 | `FadeOut` (its frame-0 table text becomes the table) |
| Page table (4 rows → 8 rows) | #1 → #3 | stays → hand-off | — |
| Index arrow | #2 | #2 | `FadeOut` |
| `ep_tag` | #2 | #2 | `FadeOut` |
| AS8 | #3 | stays → hand-off (out S10 #1) | — |
| OS token | #5 | #9 | `FadeOut` |
| Chips ×2, bolts ×2 | #5, #9 | same row | `FadeOut` |
| Gap brace + "no frames" | #7 | #8 | `FadeOut` |
| Docked terms (linear page table, valid bit, protection bits) | #1, #3, #8 | + 2 s each | fade by themselves |

**Characters:** Student surprised → excited; Professor worried → proud.
**Bridge:** "the OS keeps the table in its own frame zero" → "So what exactly is in the table?"
**Ends with:** badge; crux strip; hosts in corner mode (Student excited, Professor proud); AS8 at (−4.3, 0.3) (pages 2–5 hatched); page table (A, 8 rows, columns VPN | PFN | valid | prot) at (−0.4, 0.1).
**Implementation notes:** book §18.3 (no figure). Row values: 0→3 r-x, 1→7 rw-, 6→5 rw-, 7→2 rw-; 2–5 invalid. Notes in #1, #3 and #8 are ≥ 2.5 s apart (the dock holds one term).

### S10 — More bits: present, dirty, reference   (beats: B10, first half) · ~0:40
**Purpose:** present (swapped out), dirty, reference bits, as new columns of the same table.
**Starts with:** badge; crux strip; hosts in corner mode (Student excited, Professor proud); AS8 at (−4.3, 0.3) (pages 2–5 hatched); page table (A, 8 rows, columns VPN | PFN | valid | prot) at (−0.4, 0.1).
**Layout:** AS8 leaves; the table slides to (−1.6, 0.1) and gains three columns "P", "D", "A" (`PageTable.add_columns`; total width ≈ 4.6, x −3.9…0.7). A `Disk` (width 1.1) at (3.0, 0.3) with "swapped out" (16) under it at (3.0, −0.6).

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "A few more bits matter later, so let's just name them." | AS8 `FadeOut`. Table slides to (−1.6, 0.1); columns P, D, A grow in on its right (P = 1, D = 0, A = 0 for valid rows; blank for invalid). |
| 2 | "The present bit says whether the page is in physical memory or out on disk: swapped out." | Term note: *present bit*. The Disk + caption `FadeIn` (out: #4). Row 7's P cell flips to 0 and a coral page tile slides from the row to the disk (tile out: #4). |
| 3 | "Swapping lets the OS free memory by moving rarely used pages to disk; that's coming in a few episodes." | `ep_tag("→ Ep. 21")` under the caption (out: #4). |
| 4 | "The dirty bit says whether the page was modified since it came into memory." | Disk, caption, tile and tag `FadeOut`. Row 7's P cell returns to 1. Term note: *dirty bit*. A chip "store" hits row 1 (heap): its D cell flips to 1 (yellow pulse). |
| 5 | "And the reference bit, also called the accessed bit, says whether it was accessed recently, which helps pick which pages to keep in memory, a topic called page replacement." | Term note: *reference bit* (after the dirty note has faded). Chips "load" hit rows 0 and 6: their A cells flip to 1; row 1's A also 1. Student → curious. |

**Element ledger:**
| Element | In | Out | Exit |
|---|---|---|---|
| AS8 | S09 | #1 | `FadeOut` |
| Page table (now 7 columns) | S09 | stays → hand-off (out S11 #1) | — |
| Disk + caption | #2 | #4 | `FadeOut` |
| Swapped page tile | #2 | #4 | `FadeOut` |
| `ep_tag` | #3 | #4 | `FadeOut` |
| Chips ×3 | #4, #5 | same row | `FadeOut` on hit |
| Docked terms (present, dirty, reference) | #2, #4, #5 | + 2 s each | fade by themselves |

**Characters:** Student excited → curious (#5); Professor proud → explaining (#1).
**Bridge:** "that's a trap to the OS too" → "A few more bits matter later, so let's just name them."
**Ends with:** badge; crux strip; hosts in corner mode (Student curious, Professor explaining); page table (A, 8 rows, columns VPN | PFN | valid | prot | P | D | A) at (−1.6, 0.1); rows 0, 1, 6 have A = 1, row 1 D = 1.

### S11 — A real PTE: x86   (beats: B10, second half) · ~0:45
**Purpose:** the x86 PTE (Figure 18.5); no valid bit: P = 0 means "on disk" or "invalid", the OS decides.
**Starts with:** badge; crux strip; hosts in corner mode (Student curious, Professor explaining); page table (A, 8 rows, columns VPN | PFN | valid | prot | P | D | A) at (−1.6, 0.1); rows 0, 1, 6 have A = 1, row 1 D = 1.
**Layout:** `X86PTE()` bar 10.6 × 0.9 at (0, 0.9): PFN field (bits 31–12, 5.6 wide) then twelve 0.42-wide cells for bits 11…0 (11–9 grey "avail"), labels rotated inside (G, PAT, D, A, PCD, PWT, U/S, R/W, P), bit numbers above (mono 13). Fork under the P cell (x ≈ 5.1): two short arrows down to "on disk" at (4.0, −0.5) and "invalid" at (5.6, −0.5) (16), clear of the Professor (top ≈ −1.9). "?" above the bar's right end at (5.1, 1.75).

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "Here's a real one: a PTE from the x86." | One row of the table (row 1) lifts out and `ReplacementTransform`s into the x86 bar (out: #7); the rest of the table `FadeOut`. |
| 2 | "A present bit, P. A read/write bit. A user/supervisor bit, so user-mode code can be kept out of a page." | P, R/W, U/S cells glow in turn (blue tint). |
| 3 | "A few bits for how the hardware caches the page." | PWT, PCD, PAT, G glow together (grey tint). |
| 4 | "The accessed bit, A, and the dirty bit, D. And the frame number itself." | A and D glow (the same yellow as S10's columns); then the PFN field glows coral. |
| 5 | "Wait. Where's the valid bit?" | Student → confused. "?" pops above the bar's right end (out: #6). |
| 6 | "There isn't one. On x86, if P is zero, the page may be valid but on disk, or not valid at all. The access traps, and the OS checks its own records to tell which." | Professor → thinking. "?" `FadeOut`. P cell shows "0"; the fork arrows grow down from it to "on disk" and "invalid" (out: #7). |
| 7 | "Hardware often gives the minimum, and the OS builds the full service on top." | Professor → proud. Fork, labels and the bar `FadeOut`. |

**Element ledger:**
| Element | In | Out | Exit |
|---|---|---|---|
| Page table | S09 | #1 | row 1 becomes the bar; the rest `FadeOut` |
| x86 bar | #1 | #7 | `FadeOut` |
| "?" | #5 | #6 | `FadeOut` |
| Fork arrows + labels | #6 | #7 | `FadeOut` |

**Characters:** Student curious → confused; Professor explaining → thinking → proud.
**Bridge:** "a topic called page replacement" → "Here's a real one".
**Ends with:** badge; crux strip; hosts in corner mode (Student confused, Professor proud); empty center.
**Implementation notes:** Figure 18.5. Bit cells: 11–9 hatched grey, 8 G, 7 PAT, 6 D, 5 A, 4 PCD, 3 PWT, 2 U/S, 1 R/W, 0 P.

### S12 — Paging is also too slow   (beats: B11) · ~1:35
**Purpose:** with the table in memory, every reference first fetches a PTE: two accesses instead of one.
**Starts with:** badge; crux strip; hosts in corner mode (Student confused, Professor proud); empty center.
**Layout:** Code block (Figure 18.6 condensed, 11 lines, `CodeWalker`, font 15) top-left, ≈ 5.7 wide (x −6.5…−0.8, y −0.3…2.4). Stage at right: `CPU(size=0.8)` with A at (1.0, 1.7); a PTBR register cell ("PTBR", `KERNEL_COLOR`) under it at (1.0, 0.75) (so the access arrows never cross it); PHYS8 scaled 0.72 at (5.0, 0.35) (y −0.85…1.55, addresses on its left to x ≈ 3.8), frame 0 "page table". Arithmetic rows (mono 20) at bottom center: (−1.8, −1.0) "010101 & 110000 = 010000" and (−1.8, −1.6) "010000 >> 4 = 01". Access counter "memory accesses: 0" (20) at (1.6, −0.5).

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "The tables are big. Now the second problem: they're slow. Back to movl twenty-one, eax." | Stage (CPU + A, PTBR, PHYS8) `FadeIn` (out: #11). Address chip `AddressChip("21")` appears at the CPU's right edge (out: #9). |
| 2 | "Before the hardware can fetch from 117, it has to fetch the right PTE from the page table, *in memory*." | Frame 0 `Indicate`s; frame 7 glows faintly (target). The counter `FadeIn` (out: #11). |
| 3 | "To find the table, the hardware needs a page-table base register, holding the physical address where the running process's table starts." | Term note: *page-table base register*. The PTBR cell glows, a dashed line from it to frame 0's top (out: #11). |
| 4 | "Then it computes." | Professor → explaining. Code block `FadeIn` with its bar on line 1 (out: #11). |
| 5 | "Mask the address with 0x30, binary one-one-zero-zero-zero-zero, to keep the VPN bits: 21 becomes zero-one-zero-zero-zero-zero." | Arithmetic row 1 writes (out: #7). |
| 6 | "Shift right by four, the offset's width: page one. The PTE's address is the base register plus the VPN times the size of a PTE." | Arithmetic row 2 writes (out: #7). Bar moves to line 2. |
| 7 | "Fetch that PTE from memory." | Arithmetic rows `FadeOut`. Bar to line 3. An arrow from the CPU to frame 0 with a "1" tag, the counter ticks to 1. |
| 8 | "If it's not valid, raise a segmentation fault. If the protection bits forbid the access, a protection fault." | Bar walks lines 4–7; lines 5 and 7 flash red briefly. |
| 9 | "Otherwise, take the offset, shift the PFN left, glue them together, and *then* fetch the data." | Bar walks lines 9–11. The chip "21" retexts to "117" (blue) and travels to frame 7; second arrow with a "2" tag, counter ticks to 2. Chip `FadeOut` on arrival. |
| 10 | "So one load became two memory accesses." | Student → frustrated. Both arrows pulse. |
| 11 | "For *every* memory reference. Every instruction fetch, every load, every store. That will likely slow the process down by a factor of two or more." | Professor → worried. A big "× 2" (`KERNEL_COLOR`, 40) pops under the counter, then everything (code, stage, arrows, counter, line, "× 2") `FadeOut`. |

**Element ledger:**
| Element | In | Out | Exit |
|---|---|---|---|
| Stage: CPU + A, PTBR cell, PHYS8 (scaled) | #1 | #11 | `FadeOut` |
| Address chip "21" → "117" | #1 | #9 | `FadeOut` on arrival |
| Counter | #2 | #11 | `FadeOut` |
| PTBR dashed line | #3 | #11 | `FadeOut` |
| Code block + bar | #4 | #11 | `FadeOut` |
| Arithmetic rows | #5, #6 | #7 | `FadeOut` |
| Access arrows "1", "2" | #7, #9 | #11 | `FadeOut` |
| "× 2" | #11 | #11 | `FadeOut` |
| Docked term "page-table base register" | #3 | + 2 s | fades by itself |

**Characters:** Student confused → frustrated; Professor proud → explaining (#4) → worried.
**Bridge:** "the OS builds the full service on top" → "The tables are big. Now the second problem: they're slow."
**Ends with:** badge; crux strip; hosts in corner mode (Student frustrated, Professor worried); empty center.
**Implementation notes:** Figure 18.6, condensed to 11 lines (comments and blank lines dropped). PHYS8 here is a fresh scaled copy (A's pages in 3, 7, 5, 2; frame 0 "page table").

### S13 — A memory trace: the setup   (beats: B12, first half) · ~0:50
**Purpose:** the book's `array.c` loop, its four instructions, and the page table that maps code and array.
**Starts with:** badge; crux strip; hosts in corner mode (Student frustrated, Professor worried); empty center.
**Layout:** C snippet (`CodeWalker`, 3 lines, font 18: `int array[1000];` / `for (i = 0; i < 1000; i++)` / `    array[i] = 0;`) top-left at (−6.3, 2.3) (to x ≈ −2.4, y ≈ 1.3). Assembly listing (mono 18, 4 lines with addresses `1024 movl $0x0,(%edi,%eax,4)` / `1028 incl %eax` / `1032 cmpl $0x03e8,%eax` / `1036 jne 1024`) under it at (−6.3, 0.8) (to x ≈ −1.4, y ≈ −0.6). Page table `PageTable(rows=[(1,4),(39,7),(40,8),(41,9),(42,10)], color=coral, title="page table @ phys 1 KB")` at (2.2, 0.5) (x 1.3…3.1, y −0.7…1.9). Region tags right of the table (16): "code" level with row 1, a brace over rows 39–42 with "array" at (3.9, row-40/41 midpoint). Facts line (18, `DIM`) under the table at (2.2, −1.2): "64 KB address space · 1 KB pages".

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "To feel the cost, let's watch a real program. A loop that sets every element of a thousand-integer array to zero." | Professor → explaining. C snippet writes (out: #6). |
| 2 | "Compiled, the loop is four instructions at virtual addresses 1024 to 1036:" | Assembly listing `FadeIn`, addresses first (out: S14 #1). |
| 3 | "a move that stores a zero into the array, an increment of the index, a compare with a thousand, and a jump back." | A bar walks the four assembly lines; a loop arrow curls from line 4 back to line 1 (out: S14 #1). |
| 4 | "The setup: a sixty-four-kilobyte address space, one-kilobyte pages, and a linear page table at physical address one kilobyte." | Facts line `FadeIn` (out: S14 #1). The table frame + title `FadeIn` (rows empty) (out: S14 #1). |
| 5 | "The code sits on virtual page one, which maps to frame four." | Row 1 → 4 writes; "code" tag; the assembly addresses `Indicate` (1024 is on page 1). |
| 6 | "The array is four thousand bytes, from virtual forty thousand to forty-four thousand: pages thirty-nine to forty-two, mapped to frames seven, eight, nine and ten." | C snippet `FadeOut`. Rows 39 → 7 … 42 → 10 write in turn; brace + "array" tag (tags out: S14 #1). |

**Element ledger:**
| Element | In | Out | Exit |
|---|---|---|---|
| C snippet | #1 | #6 | `FadeOut` |
| Assembly listing + bar + loop arrow | #2, #3 | S14 #1 | `FadeOut` |
| Facts line | #4 | S14 #1 | `FadeOut` |
| Page table (trace) + tags | #4–#6 | S14 #1 | `FadeOut` |

**Characters:** Student frustrated; Professor worried → explaining.
**Bridge:** "slow the process down by a factor of two or more" → "To feel the cost, let's watch a real program."
**Ends with:** badge; crux strip; hosts in corner mode (Student frustrated, Professor explaining); assembly listing (bar on line 4, loop arrow) at (−6.3, 0.8); page table (trace: 1→4, 39→7, 40→8, 41→9, 42→10) at (2.2, 0.5) with "code"/"array" tags; facts line at (2.2, −1.2).
**Implementation notes:** book §18.5. The `...` line of the C listing is dropped.

### S14 — A memory trace: the run   (beats: B12, second half) · ~1:10
**Purpose:** ten memory accesses per iteration, half of them page-table lookups (Figure 18.7, built live).
**Starts with:** badge; crux strip; hosts in corner mode (Student frustrated, Professor explaining); assembly listing (bar on line 4, loop arrow) at (−6.3, 0.8); page table (trace: 1→4, 39→7, 40→8, 41→9, 42→10) at (2.2, 0.5) with "code"/"array" tags; facts line at (2.2, −1.2).
**Layout:** `MemoryTracePlot(strips=("page table","array","code"), n_accesses=50)` with x axis from −4.4 to 4.2: page-table strip y 1.35…2.3 (light grey ticks, `KERNEL_COLOR`-tinted), array strip y 0.0…0.95 (coral), code strip y −1.35…−0.4 (`CPU_COLOR`). Strip names on the left (16, x ≈ −5.2, right-aligned to −4.55); physical-address labels on the right (mono 13: "1024…1224", "7232…7332", "4096…4196", x 4.3…5.2). x-axis label "memory access" (14) at (0, −1.6). Counter "this iteration: 0 / 10" (20) at (0, −2.05).

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "Now run it. Each instruction fetch makes *two* references:" | Assembly, table, tags, facts `FadeOut`. The plot axes + strip names `FadeIn` (stay → #8). Counter `FadeIn` (out: #8). |
| 2 | "one to the page table to find the code's frame, then one for the instruction itself." | Access 1: a grey tick in the page-table strip (at "PageTable[1]"); access 2: a yellow tick in the code strip ("mov"). Counter 2. |
| 3 | "The move adds two more: a page-table access to translate the array address, then the store into the array." | Access 3: grey tick higher in the page-table strip ("PageTable[39]"); access 4: coral tick in the array strip. Counter 4. Small vertical labels "mov" over the code tick. |
| 4 | "So one trip through the loop is…" | Student → surprised. Accesses 5–10 (inc, cmp, jne: page-table tick + code tick each) play quickly; counter 10. |
| 5 | "Ten memory accesses. Four instruction fetches, one store into the array, and five page-table lookups." | Professor → explaining. The iteration's ticks group by strip: 4 code ticks pulse (yellow), 1 array tick (coral), 5 page-table ticks (grey). |
| 6 | "Half the traffic is just translating." | The five page-table ticks glow `KERNEL_COLOR`; "5 / 10" appears beside the page-table strip name (out: #8). |
| 7 | "Plotted over five iterations, a pattern appears: the code addresses repeat, the array creeps upward, and underneath, the page table is hit again and again." | Term note: *memory trace* (on "Plotted"). Iterations 2–5 fill in fast (`MemoryTracePlot.run_iteration`, 0.8 s each); the array ticks step up each iteration. |
| 8 | "And this is only a few lines of C. It definitely gets worse from here. The book says sorry. It isn't really sorry." | Professor → happy. The plot, the counter and "5 / 10" `FadeOut`. |

**Element ledger:**
| Element | In | Out | Exit |
|---|---|---|---|
| Assembly, table, tags, facts | S13 | #1 | `FadeOut` |
| Plot (axes, names, ticks) | #1–#7 | #8 | `FadeOut` |
| Counter | #1 | #8 | `FadeOut` |
| "5 / 10" | #6 | #8 | `FadeOut` |
| "mov" label | #3 | #8 | `FadeOut` with the plot |
| Docked term "memory trace" | #7 (on "Plotted") | + 2 s | fades by itself |

**Characters:** Student frustrated → surprised; Professor explaining → happy.
**Bridge:** S13 ends on the mapping; "Now run it." continues the same walk.
**Ends with:** badge; crux strip; hosts in corner mode (Student surprised, Professor happy); empty center.
**Implementation notes:** Figure 18.7. Per iteration the access order is: PT[1], fetch mov, PT[39], array store, PT[1], fetch inc, PT[1], fetch cmp, PT[1], fetch jne. Array store address rises by 4 per iteration (40000, 40004, …); physical = 7232 + (VA − 40000) in the book's plot (frame 7 starts at 7168; the book's axis shows 7232 for VA 40000: 40000 − 39 × 1024 = 64, so 7 × 1024 + 64 = 7232). Code PA 4096 + (VA − 1024). Term note: *memory trace* lands in #7.

### S15 — The big picture   (beats: B13) · ~0:40
**Purpose:** paging works and is flexible, but naive paging is too big and too slow.
**Starts with:** badge; crux strip; hosts in corner mode (Student surprised, Professor happy); empty center.
**Layout:** illusion split: headers (18, `DIM`) "what the process sees" at (−4.0, 2.2) and "what really happens" at (2.6, 2.2); a dashed divider at x = −2.3 from y 2.4 to −1.2. Left: AS4 at (−4.0, 0.2). Right: page table (A) at (−0.6, 0.2) and PHYS8 at (3.2, 0.3) (frame 0 OS, pages in 3, 7, 5, 2). Warning tags (`KERNEL_COLOR` frames, font 20) at (−0.9, −1.65) "too big" (with a mini tower) and (1.9, −1.65) "too slow" (with "× 2").

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "Step back. Paging cuts address spaces into pages and memory into frames of one size." | Headers + divider `FadeIn` (out: #6). AS4 `FadeIn` left, PHYS8 `FadeIn` right (both out: #6). |
| 2 | "So there's no external fragmentation, and it's flexible: sparse address spaces cost nothing for their empty pages." | Frames 1, 4, 6 pulse ("any frame fits"). |
| 3 | "A per-process page table records where each page went. The hardware splits every address, looks up the page number, and keeps the offset." | Page table (A) `FadeIn` between (out: #6); mapping arrows page → row → frame `Create` one after another, then `FadeOut` (in-and-out). |
| 4 | "But we've uncovered two real problems. Done naively, page tables take up too much memory," | Professor → worried. "too big" tag drops in (out: #6). |
| 5 | "and every reference costs an extra trip to memory." | "too slow" tag drops in (out: #6). |
| 6 | "Paging is a great idea that, so far, is too big and too slow." | Student → sad. Hold 1 s; then everything (headers, divider, AS4, table, PHYS8, tags) `FadeOut`. |

**Element ledger:**
| Element | In | Out | Exit |
|---|---|---|---|
| Headers + divider | #1 | #6 | `FadeOut` |
| AS4, PHYS8 | #1 | #6 | `FadeOut` |
| Page table (A) | #3 | #6 | `FadeOut` |
| Mapping arrows | #3 | #3 | `FadeOut` |
| "too big", "too slow" tags | #4, #5 | #6 | `FadeOut` |

**Characters:** Student surprised → sad; Professor happy → worried.
**Bridge:** "It isn't really sorry" → "Step back."
**Ends with:** badge; crux strip; hosts in corner mode (Student sad, Professor worried); empty center.

### S16 — Recap   (beats: B14) · ~0:35
**Purpose:** five takeaways.
**Starts with:** badge; crux strip; hosts in corner mode (Student sad, Professor worried); empty center.
**Layout:** header "Recap" (`VIRT`, 34) at (−3.6, 2.2). Lines left-aligned at x = −5.0 (font 24), y = 1.4, 0.6, −0.2, −1.0, −1.8. Icons at x = 4.0 (each ≤ 0.6 tall).

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "So, today:" | Crux strip `FadeOut`. Hosts → neutral. Header writes (stays → hand-off). |
| 2 | "Paging: fixed-size pages in the address space, page frames in physical memory. No external fragmentation, lots of flexibility." | "1. Paging: pages and frames, one size" + mini 4-cell grid icon. |
| 3 | "The page table is per process and maps each virtual page number to a physical frame number." | "2. Page table: VPN → PFN, per process" + mini 2-row table icon. |
| 4 | "Translation: split the address into VPN and offset, swap the VPN for the PFN, keep the offset." | "3. Swap the VPN, keep the offset" + mini bit chip (2 coral + 4 grey cells). |
| 5 | "Each PTE carries valid, protection, present, dirty and reference bits." | "4. PTE bits: V, prot, P, D, A" + mini 5-cell bit row. |
| 6 | "The cost: page tables are big, and every reference needs an extra memory access." | "5. Cost: big tables, 2× accesses" + mini tower + "× 2". Hold 1.5 s. |

**Element ledger:**
| Element | In | Out | Exit |
|---|---|---|---|
| Crux strip | S02 | #1 | `FadeOut` |
| Header, 5 lines, 5 icons | #1–#6 | stays → hand-off (out S17 #1) | — |

**Characters:** both neutral.
**Bridge:** "too big and too slow" → "So, today:" sums up first.
**Ends with:** badge; hosts in corner mode (both neutral); recap header, five lines, five icons.

### S17 — Teaser: remember the translations   (beats: B15) · ~0:30
**Purpose:** hook into 19: a small hardware cache of recent translations, the TLB.
**Starts with:** badge; hosts in corner mode (both neutral); recap header, five lines, five icons.
**Layout:** dialogue mode (content above y = 0.3). A one-strip mini trace (the page-table strip, 6.0 × 0.6, ten grey ticks repeating) at (0, 2.0). `CacheCPU(label="CPU", size=0.8, n_cells=3)` at (0, 0.95) (cache strip under the chip, y ≈ 0.4).

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "Half the accesses in that loop were the same page-table entries, again and again. Couldn't the hardware just remember them?" | Recap `FadeOut`. Hosts glide to dialogue mode. Student → curious. The mini trace strip `FadeIn` (out: #3); its repeating ticks (PT[1]) light up together. |
| 2 | "Now you're thinking like a hardware designer. A small, fast memory of recent translations, right inside the chip." | Professor → proud. The `CacheCPU` `FadeIn` (out: #3); three tick copies fly down into its cache cells, which fill with "1→4", "39→7", "1→4"… (`CacheCPU.set_value`). |
| 3 | "That's the next episode: the translation lookaside buffer, the TLB." | Student → excited. Everything (trace strip, CacheCPU, hosts, badge) `FadeOut`. End card: `VIRT` dot + "Next: 19 · TLBs" (stays, episode end). Hold 2 s. |

**Element ledger:**
| Element | In | Out | Exit |
|---|---|---|---|
| Recap | S16 | #1 | `FadeOut` |
| Mini trace strip | #1 | #3 | `FadeOut` |
| CacheCPU + tick copies | #2 | #3 | `FadeOut` (copies absorbed into cells) |
| Hosts, badge | S01 | #3 | `FadeOut` |
| End card | #3 | stays (episode end) | — |

**Characters:** Student curious → excited; Professor neutral → proud.
**Bridge:** the recap's "every reference needs an extra memory access" → the Student: "Half the accesses in that loop were the same page-table entries".
**Ends with:** end card alone ("Next: 19 · TLBs").
**Implementation notes:** cache cells hold "1→4" and "39→7" only (two distinct translations), third cell stays empty: the point is that the same two are reused.

## New assets needed
- **`ostep_lib/props/p18_paging.py`** (owner 18; reused by 19 and 20). All built from Manim primitives, palette from `style.py`.
  - `PagedAddressSpace(n_pages=4, page_bytes=16, color=coral, width=1.6, page_h=0.7, addresses=True, page_labels=True, regions=None, number_side=LEFT)`:
    a column of numbered pages (0 at top). `page(i)`, `page_center(i)`, `byte_point(i, off)`, `page_tile(i)` (a coral copy for flying),
    `mark_invalid(i)` / `mark_valid(i)` (hatch, animations), `highlight_page(i)`; parts `outline`, `dividers`, `labels`, `addresses`.
  - `PagedPhysMem(n_frames=8, frame_bytes=16, width=1.9, frame_h=0.42, reserved={0: "OS"}, addresses=True, frame_labels=True)`:
    numbered frames, free = hatched. `frame(i)`, `byte_point(i, off)`, `place(tile, i, text, color)` (animation: a tile flies into frame i),
    `place_now(i, text, color)`, `fill_frame(i, text, color)`, `clear_frame(i)`, `store_table(i, table, text)` (a table shrinks into a frame),
    `free_frames()`; parts `cells`, `hatches`, `texts`, `addresses`, `frame_labels`.
  - `PageTable(rows=[(vpn, pfn), …], columns=("VPN","PFN"), bits=None, color=coral, row_h=0.45, col_w=None, title=None)`:
    a VPN-indexed table; `pfn=None` = invalid row ("–", greyed). Columns may include "valid", "prot", "P", "D", "A", "R/W", "U/S".
    `row(i)`, `cell(i, col)`, `highlight_row(i)` / `unhighlight_row(i)`, `set_cell(i, col, text)` (animation),
    `set_bit(i, col, value)`, `invalidate(i)`, `lookup(vpn, from_point=None)` (index arrow slides to the row, row glows, PFN pulses),
    `pfn_cell(vpn)`, `add_columns(names, values)` (animation that widens the table), `row_index(vpn)`.
  - `BitChip(bits="010101", split=2, labels=("VPN","offset"), kind="virtual"|"physical", bit_names=None, cell=0.45, label_side=UP)`:
    bit cells with two braces; `set_bits(bits)`, `show_names(prefix="Va")`, `vpn_cells`, `offset_cells`, `brace_anims()`,
    `drop_offset_to(other_chip)` (animation: copies of the offset bits fall straight into another chip's offset cells), `value()`.
  - `FreeFrameList(frames, title="free list")`: chips in a row; `take(k)` / `take_frame(n)` (animations), `repack()`.
  - `X86PTE(width=10.6, height=0.9)`: Figure 18.5's bar; `field(name)` (PFN, G, PAT, D, A, PCD, PWT, U/S, R/W, P, avail), `glow(names, color)`, `set_bit(name, v)`.
- **`ostep_lib/props/p18_trace.py`**: `MemoryTracePlot(strips, x_range, n_accesses, …)`: stacked strips with left names and right
  physical labels; `tick(strip, k, frac, color)` (animation), `run_iteration(i, run_time)`, `ticks_in(strip)`.
- Reused: p15 `MMU`, `AddressChip`; `CPU`, `Disk`, `CacheCPU`, `CodeWalker`, `KernelToken`, `bolt_glyph`, `hatch_rect`, `ep_tag`, `Process`.

## Open questions
- The cold-open strip (holes of 4/6/3/7 KB, a 15 KB request) is invented to show external fragmentation; adjust to episode 16/17's visuals if they differ.
- S04: the book says the OS "grabs the first four free pages" yet places them in frames 3, 7, 5, 2. The free-list chips taken on screen are 2, 3, 5, 7 (the ones placed), so the picture stays consistent with Figure 18.2; the narration keeps the book's wording.
- S09 uses an 8-page sparse address space (pages 2–5 invalid) instead of the book's prose-only description.
- S17 reuses `CacheCPU` (10) as the TLB stand-in; episode 19 owns the real TLB prop.
