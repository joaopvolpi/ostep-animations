# 17 — Free-Space Management · Scene breakdown
> Script: Ostep/Scripts/17-vm-freespace.md · Scenes: 20 · Est. duration: ~14:00

## Visual overview
- **Core visual 1: the 30-byte strip** (S01, S05–S07). The book's free/used/free heap as a `HeapRow` of
  30 byte-cells (hatched = free, coral run = used), byte ticks 0/10/20/30 under it, and under that the
  **free-list chain**: round `MEM_COLOR` nodes ("addr 0 / len 10") linked by arrows from `head` to `NULL`,
  each node tied to its hole by a thin dashed line. Splitting and coalescing are *shown* on both at once:
  the strip changes and the node's numbers tick.
- **Core visual 2: the chunk column** (S09–S11). Figures 17.3–17.7 as one tall column (the 4KB heap at
  virtual 16KB): grey header slabs with two fields (`size`/`magic` for used chunks, `size`/`next` for free
  ones), coral bodies for allocated bytes, hatched tails for free bytes; `head`/`ptr`/`sptr` arrows on the left,
  small annotations on the right, `next` links drawn as elbow arrows in lanes just right of the column.
- **Core visual 3: the policy list** (S13–S14). The book's `head → 10 → 30 → 20 → NULL`, a request chip
  `malloc(15)`, and a scanning ring (policy) that visits nodes; the chosen node splits and its number ticks.
- **Buddy tree** (S16): Figure 17.8 as bars 64 → 32|32 → 16|16 → 8|8, split down and merged back up.
- **Mechanism vs. policy** icons (`GearPair` / `Spotlight`) frame S13 and S18.
- **Key terms (Term unveil): *coalescing* (S07), *header* (S08), *binary buddy allocator* (S16).**
  Term notes: *external fragmentation* (S01, callback from 16), *compaction* (S04), *splitting* (S06),
  *magic number* (S08), *best fit*, *worst fit* (S13), *first fit*, *address-based ordering*, *next fit* (S14),
  *segregated lists*, *slab allocator* (S15), *scaling* (S17). Spoken only: heap (unveiled in 14), free list (noted in 15),
  internal fragmentation (unveiled in 15).
- **Crux:** S02, read aloud, docks at y = 3.0, stays to S19 #1.

### Persistent assignments
| Thing | Look / place |
|---|---|
| Section badge | `SectionBadge("17 · Free-Space Management", VIRT)` at (−6.6, 3.6), S01 → S20 #4. |
| Hosts | dialogue mode in S01 and S20; corner mode S02–S19. |
| Used bytes | coral (`PROCESS_COLORS[0]`, the program that owns the heap). |
| Requests (not yet placed) | mint (`PROCESS_COLORS[1]`) blocks / chips. |
| Free bytes | hatched `HeapRow` cells; free-list nodes `MEM_COLOR` outline, fill `CARD_FILL`. |
| 30-byte strip | `HeapRow(n=30, cell=0.28, label=None)`, cell 0 at x = −4.06, y = 1.0 (spans x −4.2…4.2); ticks "0", "10", "20", "30" (font 18, `DIM`) at y = 0.62 under boundaries 0/10/20/30; region labels ("free", "used", "free", font 20) at y = 1.42 over each region's center. |
| Free-list chain | `FsFreeList` at y = −0.7: `head` (mono 20) on the left, nodes (r 0.48, two mono lines, font 16) spaced 2.1, `NULL` (mono 20) on the right; centered on x = 0. |
| Chunk column | `FsChunkColumn` x center −0.6, width 2.2 (x −1.7…0.5), top y = 2.3, bottom y = −2.0; header field height 0.3 (two fields = 0.6), used body 0.45; annotations (font 18) left-aligned at x = 1.35; pointer labels (mono 20) at x ≈ −2.5 with arrows to x = −1.75; `next` elbows in lanes x = 0.7 / 0.9 / 1.1. |
| Policy list | `FsFreeList` of sizes only (node r 0.42, mono 24), y = 0.5, spacing 2.1. |

- Props used: `HeapRow`, `heap_block`, `free_block`, `pointer_arrow`, `var_box` (p14), `CodeWalker` (p05), `Padlock` (p07),
  `KernelToken` (p06), `UserKernelBoundary` (ov), `medal_glyph`, `bookmark_glyph`, `Dial` (p08), `GearPair`, `Spotlight` (core),
  `CPU`, `tick_mark`, `x_mark`, `hatch_rect`, CruxCard, TermHighlight, SectionBadge, and new p17 props (see the end).

## Scenes

### S01 — Twenty bytes free, and still no   (beats: B01) · ~0:45
**Purpose:** external fragmentation, felt: 20 bytes free, a 15-byte request fails.
**Starts with:** empty (cut from 16's end card "Next: 17 · …").
**Layout:** dialogue mode (Student (−2.6, −1.2), Professor (2.6, −1.2), heads top ≈ −0.2). The 30-byte strip at its standard place
(y = 1.0) with ticks and region labels. A mint 15-byte request block (15 cells of the strip's size, no row) hovers at y = 2.05.
A counter "20 bytes free" (font 24) at (0, 0.15).

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "I asked for fifteen bytes. Fifteen! And malloc said no." | Badge `Write`s, hosts `FadeIn` in dialogue mode (stay → hand-off). Student → frustrated. |
| 2 | "How much memory was free?" | Professor → thinking. |
| 3 | "Twenty bytes. I counted." | Counter "20 bytes free" `FadeIn` (out: #7). |
| 4 | "Let's look at your heap. Thirty bytes in total. The first ten are free. The middle ten are in use. The last ten are free." | Professor → explaining. The strip `Create`s (hatched) with its ticks (out: #7); the coral used block grows over cells 10–19; region labels write one per sentence (out: #7). |
| 5 | "Twenty free bytes, yes. But where would you put fifteen of them in a row?" | The mint 15-byte block `FadeIn` above (out: #7), slides over the left hole (overhangs the used block, flashes red, lifts), then over the right hole (overhangs the end, flashes red). |
| 6 | "Oh. Nowhere. Each hole is only ten." | Student → surprised. The counter turns `KERNEL_COLOR`. |
| 7 | "That's the problem we met last episode, when segmentation left physical memory full of holes: external fragmentation. The free space gets chopped into little pieces of different sizes, and a request fails even though the total free space is bigger than the request. Today we open up the code that has to fight it." | Term note: *external fragmentation* (on the words). Then strip, ticks, labels, used block, mint block, counter `FadeOut`. |

**Element ledger:**
| Element | In | Out | Exit |
|---|---|---|---|
| Badge, hosts | #1 | stays → hand-off | — |
| Counter | #3 | #7 | `FadeOut` |
| Strip + ticks + used block + region labels | #4 | #7 | `FadeOut` |
| Mint request block | #5 | #7 | `FadeOut` |
| Docked term "external fragmentation" | #7 | + 2 s | fades by itself |

**Characters:** Student frustrated → surprised; Professor thinking → explaining.
**Bridge:** 16 ends on free-space management; the Student opens mid-complaint ("I asked for fifteen bytes").
**Ends with:** badge; hosts in dialogue mode (Student surprised, Professor explaining); empty center.
**Implementation notes:** Book page 1 figure. The mint block is a `VGroup` of 15 squares the size of the strip's cells.

### S02 — The Crux   (beats: B02) · ~0:45
**Purpose:** fixed sizes are easy; variable sizes are the problem, both in `malloc` and in the OS; the crux.
**Starts with:** badge; hosts in dialogue mode (Student surprised, Professor explaining); empty center.
**Layout:** hosts glide to corner mode. Left panel at (−3.3, 0.9): six equal boxes (0.5 each, `MEM_COLOR` outline, three hatched)
with a short chain glyph "free → 1 → 4 → 5" under it (mono 18) at y = 0.2. A `tick_mark` under it at y = −0.4. Right panel at
(3.3, 0.9): six blocks of odd widths (0.3…1.2, mixed hatched / coral); labels "malloc library (heap)" and "OS (segments)"
(font 20) at y = 0.15 and −0.3. Crux card (width 10) at (0, 0.3).

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "If every request were the same size, this would be easy. Chop memory into equal pieces, keep a list of the free ones, and hand out the first." | Hosts glide to corner mode. Left boxes `FadeIn`, then the chain glyph writes; the box "1" lights and turns coral (out: #4). |
| 2 | "We'll do exactly that soon, and it has a name: paging." | Tick + small `ep_tag("→ Ep. 18")` under the left panel (out: #4). |
| 3 | "The hard and interesting case is when requests come in every size." | Right panel blocks `FadeIn` one by one (out: #4). |
| 4 | "And that happens in two places we already know: inside a malloc library, which manages a process's heap, and inside an OS that uses segmentation to place segments in physical memory." | The two labels write on their clauses; then both panels, tick, tag and labels `FadeOut`. |
| 5 | "So here's what we need to figure out: How should free space be managed, when satisfying variable-sized requests?" | Crux card writes (`say_crux` with this lead-in). |
| 6 | "What strategies can be used to minimize fragmentation? What are the time and space overheads of alternate approaches?" | Subtitle fades in; hold 0.8 s; the card docks to the strip (stays → hand-off). |

**Element ledger:**
| Element | In | Out | Exit |
|---|---|---|---|
| Left panel (boxes, chain glyph), tick, ep tag | #1–#2 | #4 | `FadeOut` |
| Right panel blocks + 2 labels | #3–#4 | #4 | `FadeOut` |
| Crux card → strip | #5 | stays → hand-off (out S19 #1) | — |

**Characters:** Student surprised → curious (#3); Professor explaining.
**Bridge:** "Today we open up the code that has to fight it" → "If every request were the same size, this would be easy."
**Ends with:** badge; crux strip "How should free space be managed, when satisfying variable-sized requests?"; hosts in corner mode (Student curious, Professor explaining); empty center.
**Implementation notes:** card question = "How should free space be managed, when satisfying variable-sized requests?", subtitle = the two follow-up questions. Swap the docked card for the canonical strip right after docking.

### S03 — The interface   (beats: B03, first half) · ~0:40
**Purpose:** `malloc(size)` / `free(ptr)`: free gets no size; the heap; the free list.
**Starts with:** badge; crux strip; hosts in corner mode (Student curious, Professor explaining); empty center.
**Layout:** code card (`CodeWalker`, font 22, 2 lines) centered (0, 1.75). Heap row `HeapRow(n=12, cell=0.42, label="heap")`, cell 0
at x = −2.31, y = 0.1 (spans x −2.52…2.52). Two coral blocks: cells 2–4 and 7–8. Mini free-list chain (`FsFreeList` scale 0.6, nodes
"0/2", "5/2", "9/3") at y = −1.25, ties to the holes.

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "Before we build anything, let's fix the rules of the game. We'll play the role of a user-level malloc library." | Professor → explaining. |
| 2 | "The interface is the one from episode fourteen. malloc takes a size, the number of bytes the program wants, and returns a pointer to a region at least that big." | Code card writes (out: S04 #1); bar on line 1; `size` and `void *` indicated in turn. |
| 3 | "free takes the pointer, and nothing else. Notice that: the program never tells the library how big the chunk was. The library has to figure that out by itself." | Bar moves to line 2; `ptr` indicated; a gold "size?" tag pops right of line 2 (out: #5). Student → confused. |
| 4 | "The region the library manages is the heap." | Heap row `Create`s with its two coral blocks (stays → hand-off). |
| 5 | "And to remember which parts of it are free, it keeps a data structure called the free list. It doesn't have to be a list, really. Any structure that tracks the free chunks will do." | "size?" tag `FadeOut`. Mini chain `FadeIn` with ties to the three holes (out: #6). |
| 6 | (pause 0.5 s) | Mini chain and ties `FadeOut`. |

**Element ledger:**
| Element | In | Out | Exit |
|---|---|---|---|
| Code card + bar | #2 | S04 #1 | `FadeOut` |
| "size?" tag | #3 | #5 | `FadeOut` |
| Heap row + 2 blocks | #4 | stays → hand-off | — |
| Mini chain + ties | #5 | #6 | `FadeOut` |

**Characters:** Student curious → confused; Professor explaining.
**Bridge:** "Today we open up the code…/the crux" → "Before we build anything, let's fix the rules of the game."
**Ends with:** badge; crux strip; hosts in corner mode (Student confused, Professor explaining); code card at (0, 1.75) with the bar on line 2; heap row (12 cells, cell 0 at (−2.31, 0.1)) with coral blocks on cells 2–4 and 7–8.

### S04 — Internal, external, and two more rules   (beats: B03, second half) · ~0:40
**Purpose:** internal vs. external fragmentation; no compaction; fixed-size heap.
**Starts with:** badge; crux strip; hosts in corner mode (Student confused, Professor explaining); code card at (0, 1.75) with the bar on line 2; heap row (12 cells, cell 0 at (−2.31, 0.1)) with coral blocks on cells 2–4 and 7–8.
**Layout:** same row. Labels under the row at y = −0.55 (font 18). `var_box("p", coral)` at (−1.89, −1.35) with a pointer arrow up to block 1. Padlocks (0.38) at (−0.6, −1.35) and (3.0, 0.1).

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "You said fragmentation. The one inside the slot, from episode fifteen?" | Code card + bar `FadeOut`. Student → curious. |
| 2 | "That's the other kind. If the library hands out more than was asked for, the extra is wasted inside the chunk: internal fragmentation." | Professor → explaining. Cell 4 of block 1 lightens and gets a hatch overlay; label "asked 3, got 4" under cells 2–4 (out: #3). |
| 3 | "It happens, but today we mostly care about the external kind, the holes between chunks." | Label `FadeOut`; the hatch overlay `FadeOut`. The three holes (cells 0–1, 5–6, 9–11) pulse `KERNEL_COLOR`; label "holes between chunks" under cells 5–6 (out: #4). |
| 4 | "Two more rules. Once a chunk is handed out, it can't move. The program holds a pointer to it, so the library can't slide chunks together to close the holes." | Label `FadeOut`. `p` box and pointer arrow `FadeIn` (out: #6); block 1 nudges left, the first padlock `FadeIn` next to `p` and shakes; block 1 springs back (padlock out: #6). |
| 5 | "That trick, compaction, is off the table." | Term note: *compaction*. |
| 6 | "And the heap is one region of fixed size. Real libraries can ask the OS for more, and we'll see how later." | The row's right end wall thickens (`CPU_COLOR` line, out: #7) and the second padlock appears right of it (out: #7). `p`, its arrow and padlock 1 `FadeOut`. |
| 7 | (pause 0.5 s) | Row, blocks, wall, padlock 2 `FadeOut`. |

**Element ledger:**
| Element | In | Out | Exit |
|---|---|---|---|
| Code card + bar | S03 | #1 | `FadeOut` |
| Hatch overlay + "asked 3, got 4" | #2 | #3 | `FadeOut` |
| "holes between chunks" | #3 | #4 | `FadeOut` |
| `p` box + arrow, padlock 1 | #4 | #6 | `FadeOut` |
| Docked term "compaction" | #5 | + 2 s | fades by itself |
| Wall line, padlock 2 | #6 | #7 | `FadeOut` |
| Heap row + blocks | S03 | #7 | `FadeOut` |

**Characters:** Student confused → curious; Professor explaining.
**Bridge:** continues S03 ("Any structure that tracks the free chunks will do") with the Student's question about fragmentation.
**Ends with:** badge; crux strip; hosts in corner mode (Student curious, Professor explaining); empty center.

### S05 — The free list   (beats: B04) · ~0:40
**Purpose:** the 30-byte heap's free list: two nodes; >10 fails, =10 is easy, <10?
**Starts with:** badge; crux strip; hosts in corner mode (Student curious, Professor explaining); empty center.
**Layout:** the 30-byte strip (standard place) with ticks and region labels; free-list chain at y = −0.7 with two nodes
("addr 0 / len 10" at x = −1.05, "addr 20 / len 10" at x = 1.05), `head` at x = −3.0, `NULL` at x = 3.0; dashed ties from each node's top
to its hole's bottom center (x = −2.8 and 2.8). A request chip (mint pill, mono 20) at (0, 2.05).

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "So, back to the thirty-byte heap. What does its free list look like?" | Strip, ticks, used block, region labels `FadeIn` (stay → hand-off). |
| 2 | "Two entries. One says: a free chunk at address zero, ten bytes long." | `head` arrow and node 1 `GrowFromCenter`; its tie draws to the left hole (stay → hand-off). |
| 3 | "The other: a free chunk at address twenty, also ten bytes long. A head pointer to the first, and the last one points to null." | Node 2 + tie + arrow + `NULL` (stay → hand-off). The `head` label `Indicate`s, then `NULL`. |
| 4 | "A request for more than ten bytes fails: it returns null." | Chip "malloc(12)" `FadeIn` (out: #6); the scan dot runs along the chain, both nodes flash red, `NULL` flashes. |
| 5 | "A request for exactly ten is easy: either chunk will do." | Chip retexts "malloc(10)"; both nodes flash green. |
| 6 | "But what about a request for less than ten?" | Chip retexts "malloc(1)?", then `FadeOut`. Student → curious. |

**Element ledger:**
| Element | In | Out | Exit |
|---|---|---|---|
| Strip + ticks + used block + labels | #1 | stays → hand-off | — |
| Chain (head, 2 nodes, arrows, NULL) + ties | #2–#3 | stays → hand-off | — |
| Request chip | #4 | #6 | `FadeOut` |

**Characters:** Student curious; Professor explaining.
**Bridge:** "…compaction off the table… fixed size" → "So, back to the thirty-byte heap."
**Ends with:** badge; crux strip; hosts in corner mode (Student curious, Professor explaining); 30-byte strip (free/used/free) with ticks and labels; chain `head → [addr 0, len 10] → [addr 20, len 10] → NULL` at y = −0.7 with ties.

### S06 — Splitting   (beats: B05) · ~0:40
**Purpose:** a 1-byte request splits the second chunk: returns 20; node becomes addr 21 / len 9.
**Starts with:** badge; crux strip; hosts in corner mode (Student curious, Professor explaining); 30-byte strip (free/used/free) with ticks and labels; chain `head → [addr 0, len 10] → [addr 20, len 10] → NULL` at y = −0.7 with ties.
**Layout:** as before. "ptr = 20" (mono 20, mint) at (2.0, 2.05) with a short arrow down to cell 20's top.

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "Say the program asks for a single byte. The allocator finds a free chunk that can satisfy the request, and cuts it in two." | Node 2 and the right hole glow; a thin cut line flashes at boundary 21 (in-and-out). |
| 2 | "The first piece goes to the caller. The second stays on the list. That's called splitting." | A mint one-cell block grows on cell 20 (out: S07 #1). Term note: *splitting*. |
| 3 | "If it picks the second chunk, malloc returns twenty, the address of the one-byte region." | "ptr = 20" + arrow `FadeIn` (out: S07 #1). |
| 4 | "And the list barely changes: the free chunk now starts at twenty-one, and it is nine bytes long." | Node 2 retexts "addr 21 / len 9" (one field at a time); its tie slides to the new hole's center. The right "free" label shifts right a little. |
| 5 | "For now we're pretending there's no bookkeeping in the heap at all. That's unrealistic, and we'll fix it in a minute." | Professor → thinking. |

**Element ledger:**
| Element | In | Out | Exit |
|---|---|---|---|
| Cut line | #1 | #1 | flash |
| Mint 1-byte block | #2 | S07 #1 | `FadeOut` |
| "ptr = 20" + arrow | #3 | S07 #1 | `FadeOut` |
| Docked term "splitting" | #2 | + 2 s | fades by itself |
| Strip, chain, ties | S05 | stays → hand-off | — |

**Characters:** Student curious; Professor explaining → thinking.
**Bridge:** "what about a request for less than ten?" → "Say the program asks for a single byte."
**Ends with:** badge; crux strip; hosts in corner mode (Student curious, Professor thinking); 30-byte strip (free 0–10, used 10–20, mint byte 20, free 21–30) with ticks and labels; chain `head → [addr 0, len 10] → [addr 21, len 9] → NULL` with ties; "ptr = 20" with its arrow.

### S07 — Coalescing   (beats: B06) · ~1:00
**Purpose:** freeing the middle chunk without merging leaves 3×10; coalescing restores one 30.
**Starts with:** badge; crux strip; hosts in corner mode (Student curious, Professor thinking); 30-byte strip (free 0–10, used 10–20, mint byte 20, free 21–30) with ticks and labels; chain `head → [addr 0, len 10] → [addr 21, len 9] → NULL` with ties; "ptr = 20" with its arrow.
**Layout:** three-node chain (`[10,10]` at x = −2.1, `[0,10]` at 0, `[20,10]` at 2.1; `head` −4.0, `NULL` 4.0). Thin "walls" (`MEM_COLOR` lines, 0.5 tall) at
boundaries 10 and 20 once all is free. A mint 20-cell request block at y = 2.05.

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "Splitting cuts chunks up. So something must glue them back together. Back to the original heap: free ten, used ten, free ten." | Mint byte and "ptr = 20" `FadeOut`; node 2 retexts back to "addr 20 / len 10", its tie and the label slide back. |
| 2 | "Now the program frees the middle chunk." | The used block `free_block`s into hatched cells; its label "used" → "free". Walls at boundaries 10 and 20 `Create` (out: #6). |
| 3 | "If the library simply adds it to the list, we get three entries: ten bytes at ten, ten bytes at zero, ten bytes at twenty." | The chain re-lays out: a new node "addr 10 / len 10" drops in at the head, the others slide right; ties re-draw (all out: #6 via merge). |
| 4 | "But the whole heap is free now. All thirty bytes." | Student → confused. |
| 5 | "And yet a request for twenty fails. The list says: three chunks of ten. A simple scan never sees anything bigger." | Professor → worried. The mint 20-block `FadeIn` above (out: #5 end), tries positions 0 and 10 against the walls (red flash each), then `FadeOut`. |
| 6 | "The fix: when a chunk is freed, look at the addresses of the chunk you're returning and of the nearby free chunks. If the new chunk sits right next to one, or two, existing free chunks, merge them into one larger free chunk. That's coalescing." | The freed middle region glows; arrows of light point left and right to its neighbours; the walls `Uncreate`; the three region labels transform into one "free" at the center; the three nodes merge (`ReplacementTransform`) into one node "addr 0 / len 30", single tie to the strip's center. Term unveil: *coalescing* (on "coalescing"). |
| 7 | "After it, the list has one entry: thirty bytes at address zero. Exactly the heap we started with, before any allocation." | Professor → happy. Node `Indicate`s. Then strip, ticks, label, chain, tie `FadeOut`. |

**Element ledger:**
| Element | In | Out | Exit |
|---|---|---|---|
| Mint byte, "ptr = 20" | S06 | #1 | `FadeOut` |
| Walls ×2 | #2 | #6 | `Uncreate` |
| 3-node chain → 1 node + ties | #3 | #7 | merge at #6, `FadeOut` at #7 |
| Mint 20-block | #5 | #5 | `FadeOut` |
| Strip + ticks + labels | S05 | #7 | `FadeOut` |

**Characters:** Student curious → confused; Professor thinking → worried → happy (#7).
**Bridge:** "we'll fix it in a minute" → "Splitting cuts chunks up. So something must glue them back together."
**Ends with:** badge; crux strip; hosts in corner mode (Student confused, Professor happy); empty center.

### S08 — How big was that chunk?   (beats: B07) · ~1:10
**Purpose:** the header before each chunk (size, magic); `free` steps back one header; search for N + header.
**Starts with:** badge; crux strip; hosts in corner mode (Student confused, Professor happy); empty center.
**Layout:** Figure 17.2 at center-left: block width 2.2 at x = −1.4: header slab (two fields, 0.35 each, "size: 20" / "magic: 1234567",
mono 18, `CARD_FILL` with `DIM` stroke) from y = 2.2 to 1.5; coral body from 1.5 to −0.2. `ptr` (mono 20) at x = −3.4 with an arrow to
(−2.55, 1.5); `hptr` at x = −3.4 with an arrow to (−2.55, 2.2). Right of the block: annotation "the 20 bytes returned to caller" (font 18)
at x = 0.0, y = 0.65, with a thin brace along the body. Code card (`CodeWalker`, font 20, 1 line) at (0, −1.15).

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "Now the bookkeeping we skipped. Remember, free gets only a pointer. So how does the library know how much to put back on the list?" | Coral body + `ptr` arrow `FadeIn` (stay; out #8); a gold "?" next to the body (out: #2). |
| 2 | "Most allocators store a little extra information in a header, kept in memory just before the chunk they hand out." | "?" `FadeOut`. The header slab slides down onto the top of the body (stays; out #8). Term unveil: *header* (on "header"). |
| 3 | "The program calls malloc of twenty, and gets back ptr. Right above ptr sits the header. It holds at least the size, twenty." | Brace + annotation `FadeIn` (out: #7); field "size: 20" glows. |
| 4 | "Ours also holds a magic number, a fixed value like one-two-three-four-five-six-seven, for a quick integrity check." | Field "magic: 1234567" glows. Term note: *magic number*. |
| 5 | "When the program calls free of ptr, the library does simple pointer arithmetic: step back by the size of one header, and you are on the header." | Code card `header_t *hptr = (header_t *) ptr - 1;` writes (out: #8). A copy of the `ptr` arrow slides up 0.7 and becomes the `hptr` arrow (out: #8). |
| 6 | "It checks that the magic number is right. And it reads the size." | `tick_mark` pops right of the magic field (out: #7); the size field flashes. |
| 7 | "So a freed chunk is twenty bytes? Twenty plus the header. That small detail matters. When the program asks for N bytes, the library doesn't look for a free chunk of N. It looks for N plus the size of the header." | Student → curious, then Professor → explaining. Tick and annotation `FadeOut`; a brace "N + header" (font 20) spans the whole block on the right (out: #8). |
| 8 | (pause 0.6 s) | Block, header, arrows, brace, code `FadeOut`. |

**Element ledger:**
| Element | In | Out | Exit |
|---|---|---|---|
| Body + `ptr` arrow | #1 | #8 | `FadeOut` |
| "?" | #1 | #2 | `FadeOut` |
| Header slab | #2 | #8 | `FadeOut` |
| Brace + annotation | #3 | #7 | `FadeOut` |
| Docked term "magic number" | #4 | + 2 s | fades by itself |
| Code card, `hptr` arrow | #5 | #8 | `FadeOut` |
| Tick | #6 | #7 | `FadeOut` |
| "N + header" brace | #7 | #8 | `FadeOut` |

**Characters:** Student confused → curious; Professor happy → explaining.
**Bridge:** "Exactly the heap we started with" → "Now the bookkeeping we skipped."
**Ends with:** badge; crux strip; hosts in corner mode (Student curious, Professor explaining); empty center.
**Implementation notes:** Figures 17.1/17.2. The book narrates the size check (`assert`); we show it as a tick, not code.

### S09 — A list inside the free space   (beats: B08) · ~1:00
**Purpose:** the free list can't use `malloc`; it lives inside the free space: one node {size 4088, next 0} at the start of a 4KB heap.
**Starts with:** badge; crux strip; hosts in corner mode (Student curious, Professor explaining); empty center.
**Layout:** code card `node_t` (`CodeWalker`, font 18, 4 lines) at (−4.3, 0.0) (x ≈ −6.2…−2.4). Chunk column (standard place) with one free
header (`size: 4088` / `next: 0`) at the top and a hatched tail to the bottom. `head` at x = −2.5, y = 2.0 with arrow to the header.
Annotations at x = 1.35: "[virtual address: 16KB]" (y = 2.15), "4KB heap (from mmap)" (y = 0.0).

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "One more puzzle. So far the free list has been a picture. Where does it actually live?" | Professor → thinking. A ghost free-list node (dashed, mono "?") floats at (−0.6, 0.6) (out: #4). |
| 2 | "Easy. Every time you need a new node, call malloc." | Student → excited. |
| 3 | "From inside malloc?" | Professor → happy. A small loop arrow circles the ghost (out: #4). |
| 4 | "…Oh." | Student → sad. Ghost + loop `FadeOut`. |
| 5 | "Right. The library can't call itself. Instead, it builds the list inside the free space itself. Sounds weird. It isn't that weird." | Professor → explaining. The empty column (hatched) `Create`s (stays → hand-off). |
| 6 | "Say the heap is four kilobytes, 4096 bytes, obtained from the OS with mmap." | Annotation "4KB heap (from mmap)" `FadeIn` (out: #9). |
| 7 | "Each node of the list is just two fields: a size, and a pointer to the next node." | Code card writes (out: #9). |
| 8 | "At the start, there is one node, sitting at the very beginning of the heap. Its next is null." | The header slab with "size: —" / "next: 0" drops into the top of the column; `head` + arrow `FadeIn` (all stay → hand-off). |
| 9 | "And its size is 4096 minus the size of the node itself: 4088 bytes. Say this heap starts at virtual address sixteen kilobytes." | "size: —" retexts "size: 4088". Code card and "4KB heap" annotation `FadeOut`; "[virtual address: 16KB]" `FadeIn` (stays → hand-off). |

**Element ledger:**
| Element | In | Out | Exit |
|---|---|---|---|
| Ghost node + loop arrow | #1, #3 | #4 | `FadeOut` |
| Column (hatched) | #5 | stays → hand-off | — |
| "4KB heap" annotation | #6 | #9 | `FadeOut` |
| Code card | #7 | #9 | `FadeOut` |
| Free header (4088, 0), `head` arrow | #8 | stays → hand-off | — |
| "[virtual address: 16KB]" | #9 | stays → hand-off | — |

**Characters:** Student curious → excited → sad; Professor explaining → thinking → happy → explaining.
**Bridge:** "It looks for N plus the size of the header" → "One more puzzle. So far the free list has been a picture."
**Ends with:** badge; crux strip; hosts in corner mode (Student sad, Professor explaining); chunk column with one free header `size: 4088 / next: 0` at its top and a hatched tail; `head` arrow to the header; "[virtual address: 16KB]" at (1.35, 2.15).
**Implementation notes:** Figure 17.3. `mmap` arguments are not shown.

### S10 — Three allocations   (beats: B09) · ~0:55
**Purpose:** a 100-byte request takes 108 bytes; the free node shrinks to 3980; after three, 3764.
**Starts with:** badge; crux strip; hosts in corner mode (Student sad, Professor explaining); chunk column with one free header `size: 4088 / next: 0` at its top and a hatched tail; `head` arrow to the header; "[virtual address: 16KB]" at (1.35, 2.15).
**Layout:** column as before. Each allocated chunk: header slab (`size: 100` / `magic: 1234567`) + coral body 0.45 with "· · ·". Annotations at x = 1.35
next to each body: "100 bytes allocated". A mint request chip "malloc(100)" at (−3.6, 1.2).

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "Now the program asks for a hundred bytes. There's only one free chunk, so it's chosen, and split." | Student → curious. Chip `FadeIn` (out: #4); the free header glows. |
| 2 | "The first part gets an eight-byte header plus the hundred bytes, so one hundred and eight bytes in all. The library returns a pointer just past the header." | The free header slides down 1.05; in its place chunk 1 (header + body) grows from the top (stays → hand-off). A brace "108" on the right, briefly (in-and-out). `ptr` arrow appears at chunk 1's body top (out: #4). |
| 3 | "The rest stays free, and the single node shrinks: 4088 minus 108, that's 3980." | `head` arrow follows the header; "size: 4088" retexts "size: 3980". Annotation "100 bytes allocated" by chunk 1 (stays). |
| 4 | "Two more requests of a hundred bytes each." | `ptr` and chip `FadeOut`. Chunks 2 and 3 grow in turn (header moves down 1.05 each time); size ticks 3980 → 3872 → 3764; their annotations appear (stay). |
| 5 | "Now the first three hundred and twenty-four bytes of the heap are allocated: three headers, three hundred-byte regions." | A brace "324 bytes" left of the three chunks (x ≈ −1.9) (out: #6). |
| 6 | "The free list is still dull: one node, pointed to by head, now 3764 bytes." | Brace `FadeOut`. The `head` arrow `Indicate`s. Annotation "free 3764-byte chunk" by the tail (stays). |

**Element ledger:**
| Element | In | Out | Exit |
|---|---|---|---|
| Request chip | #1 | #4 | `FadeOut` |
| Chunks 1–3 (headers + bodies) + annotations | #2–#4 | stays → hand-off | — |
| "108" brace | #2 | #2 | flash |
| `ptr` arrow | #2 | #4 | `FadeOut` |
| "324 bytes" brace | #5 | #6 | `FadeOut` |
| Free header (now 3764), `head` arrow, tail annotation | S09/#6 | stays → hand-off | — |

**Characters:** Student sad → curious; Professor explaining.
**Bridge:** "Say this heap starts at virtual address sixteen kilobytes" → "Now the program asks for a hundred bytes."
**Ends with:** badge; crux strip; hosts in corner mode (Student curious, Professor explaining); column: chunks 1–3 (`size: 100 / magic: 1234567` + coral body, each annotated "100 bytes allocated"), free header `size: 3764 / next: 0` + tail ("free 3764-byte chunk"); `head` arrow to the free header; "[virtual address: 16KB]".
**Implementation notes:** Figures 17.4, 17.5.

### S11 — Freeing, and the mess   (beats: B10) · ~1:15
**Purpose:** `free(16500)` puts chunk 2 at the head of the list; freeing the rest without coalescing gives a scrambled 4-node list; coalescing fixes it.
**Starts with:** badge; crux strip; hosts in corner mode (Student curious, Professor explaining); column: chunks 1–3 (`size: 100 / magic: 1234567` + coral body, each annotated "100 bytes allocated"), free header `size: 3764 / next: 0` + tail ("free 3764-byte chunk"); `head` arrow to the free header; "[virtual address: 16KB]".
**Layout:** column as before. `sptr` at x = −2.5 with an arrow to chunk 2's body top. Chip "free(16500)" at (−4.3, −0.3) and the sum
"16384 + 108 + 8 = 16500" (mono 20) under it at (−4.3, −0.9). Next-links as elbow arrows right of the column, lanes x = 0.7 (chunk 2 → free),
0.9 (chunk 1 → chunk 2), 1.1 (chunk 3 → chunk 1). Annotations at x = 1.35 ("(now free)").

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "Now the program returns the middle chunk: free of 16500." | Mint chip `FadeIn` (out: #3); `sptr` + arrow `FadeIn` (out: #3). |
| 2 | "That's the start of the heap, 16384, plus the first chunk's 108 bytes, plus this chunk's own eight-byte header." | The sum writes term by term (out: #3). |
| 3 | "The library reads the header, sees a hundred bytes, and inserts the chunk at the head of the free list. Its next points to the big chunk." | Chip, sum, `sptr` `FadeOut`. Chunk 2's body turns hatched; its field "magic: 1234567" retexts "next: 16708"; its annotation becomes "(now free)"; elbow arrow lane 0.7 draws to the free header (out: #7); the `head` arrow moves to chunk 2's header. |
| 4 | "Our list finally has two entries. And yes, the free space is fragmented. Unfortunate, but common." | Professor → worried. The two free headers glow in turn. |
| 5 | "Now the last two chunks are freed as well. Without coalescing, here's the result: four free chunks, a hundred, a hundred, a hundred, and the big one, linked in a scrambled order." | Chunk 1 frees: "next: 16492", lane 0.9 arrow to chunk 2 (out: #7). Chunk 3 frees: "next: 16384", lane 1.1 arrow up to chunk 1 (out: #7); `head` moves to chunk 3; annotations "(now free)". |
| 6 | "Everything's free, and it looks like a mess." | Student → surprised. The three elbows pulse in list order (head → 3 → 1 → 2 → big). |
| 7 | "Because we forgot to coalesce. Go through the list, merge the neighbours, and the heap is whole again." | Professor → explaining. Elbows `Uncreate`; the chunks fade into one free header at the top (`size: 4088` / `next: 0`) + one hatched tail; annotations `FadeOut`; `head` arrow to the top. |
| 8 | (pause 0.5 s) | Column, header, `head` arrow, "[virtual address: 16KB]" `FadeOut`. |

**Element ledger:**
| Element | In | Out | Exit |
|---|---|---|---|
| Chip, sum, `sptr` arrow | #1–#2 | #3 | `FadeOut` |
| Elbow arrows ×3 | #3, #5 | #7 | `Uncreate` |
| Chunks / headers / annotations | S10 | #7 | merge + `FadeOut` |
| Column, merged header, `head`, address tag | S09 | #8 | `FadeOut` |

**Characters:** Student curious → surprised; Professor explaining → worried → explaining.
**Bridge:** "one node, pointed to by head, now 3764 bytes" → "Now the program returns the middle chunk."
**Ends with:** badge; crux strip; hosts in corner mode (Student surprised, Professor explaining); empty center.
**Implementation notes:** Figures 17.6, 17.7. The book's next values: chunk 2 → 16708 (big chunk), chunk 1 → 16492 (chunk 2), chunk 3 → 16384 (chunk 1); head → chunk 3.

### S12 — Running out   (beats: B11) · ~0:35
**Purpose:** when the heap is full: fail with NULL, or ask the OS (`sbrk`) for more.
**Starts with:** badge; crux strip; hosts in corner mode (Student surprised, Professor explaining); empty center.
**Layout:** `HeapRow(n=10, cell=0.42, label="heap")` cell 0 at (−3.0, 1.3), all cells coral. Request chip at (2.6, 1.3). User/kernel line at y = 0.2
(x −4.5…4.5); `KernelToken` (scale 0.8) at (0, −0.75).

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "One last mechanism. What should the library do when the heap runs out of space?" | Full heap row `FadeIn` (stays; out #5). Mint chip "malloc(50)" `FadeIn` (out: #3), slides at the row and bounces. |
| 2 | "The simplest answer is to fail, and return null. In some cases that's the only option." | "NULL" (mono 24, `DIM`) appears under the chip (out: #3). |
| 3 | "And it's an honorable approach. You tried, and though you failed, you fought the good fight." | Professor → proud. A small `medal_glyph` pins next to "NULL"; then chip, NULL, medal `FadeOut`. |
| 4 | "Most allocators start with a small heap, and ask the OS for more when they run out. On most UNIX systems that's a system call like sbrk." | Boundary draws (out: #5); OS token `FadeIn` (out: #5). A chip "sbrk" travels from the row's right end down across the line to the token (line flashes). |
| 5 | "The OS finds free physical pages, maps them into the address space of the process, and returns the new end of the heap. Now the request can be served." | Token hops; the chip returns up across the line and `FadeOut`; four hatched cells extend the row to the right; a mint 3-cell block lands in them. Then row, blocks, line, token `FadeOut`. |

**Element ledger:**
| Element | In | Out | Exit |
|---|---|---|---|
| Heap row + blocks (+ extension) | #1 | #5 | `FadeOut` |
| Request chip, NULL, medal | #1–#3 | #3 | `FadeOut` |
| Boundary, OS token | #4 | #5 | `FadeOut` |
| "sbrk" chip | #4 | #5 | `FadeOut` |

**Characters:** Student surprised → curious; Professor explaining → proud → explaining.
**Bridge:** "the heap is whole again" → "One last mechanism. What should the library do when the heap runs out of space?"
**Ends with:** badge; crux strip; hosts in corner mode (Student curious, Professor explaining); empty center.

### S13 — Best fit and worst fit   (beats: B12) · ~1:10
**Purpose:** policy: no best approach; best fit (20 → 5) and worst fit (30 → 15), both scan the whole list.
**Starts with:** badge; crux strip; hosts in corner mode (Student curious, Professor explaining); empty center.
**Layout:** a `GearPair` (0.6) at (−3.0, 1.0) and a `Spotlight` (0.8) at (3.0, 1.0) for the mechanism → policy line. Policy list
`head → 10 → 30 → 20 → NULL` (nodes at x = −2.1, 0, 2.1; `head` −4.1, `NULL` 4.0) at y = 0.5. Request chip "malloc(15)" (mint) at (0, 1.75).
Scan ring (`CPU_COLOR`, r 0.55) visits nodes. Tag "search: whole list" (font 20, `DIM`) at (0, −0.7).

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "That's the machinery. Now the decisions: when several free chunks could serve a request, which one should we pick? That's policy." | Gears `FadeIn` and spin (out: #2); then the spotlight `FadeIn` (out: #2). |
| 2 | "The ideal allocator is fast and minimizes fragmentation. But the stream of malloc and free calls is decided by the program, and it can be anything. Any strategy can do badly given the wrong inputs. So there's no "best" approach, only trade-offs." | Gears + spotlight `FadeOut`. |
| 3 | "Take a free list with three chunks: ten, thirty, and twenty. Headers ignored. A request comes for fifteen." | Policy list `FadeIn` (stays → hand-off). Chip `FadeIn` (stays → hand-off). |
| 4 | "Best fit: search the entire list, and among the chunks big enough, return the smallest. Here, twenty." | Term note: *best fit*. Ring visits 10 (red flash), 30 (green flash), 20 (green flash), then settles on 20 (out: #6). Tag "search: whole list" `FadeIn` (out: S14 #1). |
| 5 | "The list becomes ten, thirty, five. The idea is to waste as little as possible. But notice that leftover five: best fit tends to leave tiny chunks behind. And a naive search through the whole list is slow." | A mint "15" flies from node 20 into the chip; node retexts "5"; the "5" pulses `KERNEL_COLOR`. |
| 6 | "Worst fit is the opposite: find the largest chunk, return fifteen bytes of it, keep the rest. Here, thirty." | Node "5" retexts "20" (reset). Ring `FadeOut`, then a new ring scans all three and settles on 30 (out: #7). Term note: *worst fit*. |
| 7 | "The list becomes ten, fifteen, twenty. The hope is to leave big chunks free instead of lots of small ones. But it also searches the whole list, and most studies show it does badly: more fragmentation, still high overheads." | Node 30 retexts "15". Tag pulses; a small `x_mark` (out: S14 #1) right of the tag on "does badly". Ring `FadeOut`. Student → bored. |

**Element ledger:**
| Element | In | Out | Exit |
|---|---|---|---|
| Gears, spotlight | #1 | #2 | `FadeOut` |
| Policy list | #3 | stays → hand-off | — |
| Request chip | #3 | stays → hand-off | — |
| Ring (best) | #4 | #6 | `FadeOut` |
| Tag "search: whole list" | #4 | stays → hand-off (out S14 #1) | — |
| Docked terms "best fit", "worst fit" | #4, #6 | + 2 s | fade by themselves |
| Ring (worst) | #6 | #7 | `FadeOut` |
| `x_mark` | #7 | stays → hand-off (out S14 #1) | — |

**Characters:** Student curious → bored (#7); Professor explaining.
**Bridge:** "Now the request can be served" → "That's the machinery. Now the decisions."
**Ends with:** badge; crux strip; hosts in corner mode (Student bored, Professor explaining); policy list `head → 10 → 15 → 20 → NULL` at y = 0.5; chip "malloc(15)" at (0, 1.75); tag "search: whole list" at (0, −0.7) with an `x_mark` right of it.

### S14 — First fit and next fit   (beats: B13) · ~0:55
**Purpose:** first fit stops early; address-based ordering keeps neighbours together; next fit resumes where it stopped.
**Starts with:** badge; crux strip; hosts in corner mode (Student bored, Professor explaining); policy list `head → 10 → 15 → 20 → NULL` at y = 0.5; chip "malloc(15)" at (0, 1.75); tag "search: whole list" at (0, −0.7) with an `x_mark` right of it.
**Layout:** same list. A memory bar (8.0 × 0.35, x −4…4) at y = −0.95: coral used stretches with three hatched free chunks at x −3.6…−2.6 (20),
−1.2…−0.7 (10) and 1.2…2.7 (30); thin dashed ties from each node's bottom to its chunk. `bookmark_glyph` (0.35) above a node at y = 1.15.

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "Both of them read the entire list. Every time?" | Tag and `x_mark` `FadeOut`. Node "15" retexts "30" (reset). |
| 2 | "Then don't. First fit: walk the list and take the first chunk that's big enough." | Professor → happy. Term note: *first fit*. A ring visits 10 (red), stops on 30 (green) (out: #3); node 20 dims to 0.4. |
| 3 | "In our example, first fit also picks thirty, the same result as worst fit. The difference is the search: first fit stops as soon as it finds one. That's speed. The downside: the beginning of the list slowly fills with small leftover pieces." | Node 30 retexts "15"; a small mint "15" flies into the chip. Ring `FadeOut`; node 20 un-dims. Two tiny extra nodes ("3", "2") pop in at the front of the list, squeezing it (in-and-out: they `FadeOut` at the end of the row, and the list relays back to 10, 30, 20). |
| 4 | "So the order of the list matters. One approach is address-based ordering: keep the list sorted by address." | Chip `FadeOut`. Memory bar + ties `FadeIn` (out: #7); the ties cross. Term note: *address-based ordering*. The nodes reorder to 20, 10, 30 (address order); ties straighten. |
| 5 | "Then neighbours in memory are neighbours in the list, coalescing becomes easier, and fragmentation tends to drop." | Adjacent pairs pulse together on the bar and in the list. |
| 6 | "Next fit is a small twist. Instead of starting every search at the beginning, keep a pointer to where you stopped last time, and continue from there. The searches spread through the whole list, and the front doesn't get splintered. Performance is about the same as first fit." | Term note: *next fit*. The bookmark lands above node 2 (out: #7); a ring starts at node 2, moves to node 3, and the bookmark follows; ring `FadeOut`. |
| 7 | (pause 0.5 s) | List, bar, ties, bookmark `FadeOut`. |

**Element ledger:**
| Element | In | Out | Exit |
|---|---|---|---|
| Tag, `x_mark` | S13 | #1 | `FadeOut` |
| Ring (first fit) | #2 | #3 | `FadeOut` |
| Chip | S13 | #4 | `FadeOut` |
| Tiny nodes "3", "2" | #3 | #3 | `FadeOut` |
| Memory bar + ties | #4 | #7 | `FadeOut` |
| Bookmark, ring (next fit) | #6 | #7 / #6 | `FadeOut` |
| Policy list | S13 | #7 | `FadeOut` |
| Docked terms ×3 | #2, #4, #6 | + 2 s | fade by themselves |

**Characters:** Student bored → curious (#4); Professor happy → explaining.
**Bridge:** S13 ends on "worst fit… does badly"; the bored Student: "Both of them read the entire list. Every time?"
**Ends with:** badge; crux strip; hosts in corner mode (Student curious, Professor happy); empty center.

### S15 — A list per size   (beats: B14) · ~1:05
**Purpose:** segregated lists for popular sizes; Bonwick's slab allocator (object caches, slabs, pre-initialized objects).
**Starts with:** badge; crux strip; hosts in corner mode (Student curious, Professor happy); empty center.
**Layout:** general pool: rounded rectangle 3.2 × 2.6 (`MEM_COLOR`) at (−2.8, 0.2) with label "general allocator" (font 20) inside its top, holding
five odd hatched / coral blocks. Cache 1 at (2.4, 1.2): a row of five identical cells (0.38) with label above "32-byte objects" (font 18).
Cache 2 at (2.4, −0.6), same shape, label "inode cache". Request chips enter at (−0.2, 2.0).

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "Beyond these basics, people have tried many other ideas. Here are two." | General pool `FadeIn` (out: #7). |
| 2 | "First: segregated lists. If a program makes one or two popular-sized requests over and over, keep a separate list just for objects of that size. Everything else goes to a general allocator." | Term note: *segregated lists*. Cache 1 `FadeIn` (out: #7). A chip "malloc(32)" drops straight into a cell of cache 1; a chip "malloc(200)" drops into the pool (both `FadeOut` on landing). |
| 3 | "Fragmentation is much less of a concern, and requests of the right size are fast: no search at all." | Two more "32" chips snap into cache 1 instantly; a `tick_mark` next to cache 1 (out: #4). |
| 4 | "But how much memory do you give each list?" | Student → curious. Tick `FadeOut`; a gold "?" between pool and cache 1 (out: #5). |
| 5 | "The right question. One famous answer is the slab allocator, by Jeff Bonwick, for the Solaris kernel." | Professor → proud. "?" `FadeOut`. Term note: *slab allocator*. |
| 6 | "When the kernel boots, it creates a few object caches, one per kind of kernel object that gets requested often: locks, file-system inodes, and so on. Each one is a segregated free list. When a cache runs low, it asks the general allocator for some slabs of memory." | Cache 1's label → "lock cache"; cache 2 `FadeIn` (out: #7). A gold slab strip (six cells) slides from the pool to cache 2 and docks under it (out: #7). |
| 7 | "When all the objects in a slab are free, the general allocator can take it back, for example when the VM system needs memory. And one more trick: freed objects stay initialized, so the kernel skips the costly setup next time." | The slab's cells empty and it slides back into the pool; small dots ("ready") appear in cache 1's free cells. Then pool, caches, slab, dots `FadeOut`. |

**Element ledger:**
| Element | In | Out | Exit |
|---|---|---|---|
| General pool | #1 | #7 | `FadeOut` |
| Cache 1 (+ label) | #2 | #7 | `FadeOut` |
| Request chips | #2–#3 | same row | `FadeOut` on landing |
| Tick | #3 | #4 | `FadeOut` |
| "?" | #4 | #5 | `FadeOut` |
| Cache 2, slab strip, ready dots | #6–#7 | #7 | `FadeOut` |
| Docked terms ×2 | #2, #5 | + 2 s | fade by themselves |

**Characters:** Student curious; Professor happy → proud.
**Bridge:** "Performance is about the same as first fit" → "Beyond these basics, people have tried many other ideas. Here are two."
**Ends with:** badge; crux strip; hosts in corner mode (Student curious, Professor proud); empty center.

### S16 — The buddy allocator   (beats: B15) · ~1:15
**Purpose:** split by halves to a power-of-two block (internal fragmentation); free merges with the buddy, recursively; buddies differ in one bit.
**Starts with:** badge; crux strip; hosts in corner mode (Student curious, Professor proud); empty center.
**Layout:** Figure 17.8 as bars (height 0.5, `MEM_COLOR` outline, hatched): 64KB (x −4…4) at y = 1.9; 32|32 at y = 1.0; 16|16 (left half) at y = 0.1;
8|8 (x −4…−2) at y = −0.8; short parent → child arrows. Request chip "malloc(7KB)" at (2.6, −0.8). Binary lines (mono 22) at (2.4, −0.55) and (2.4, −1.15).

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "The second idea starts from what we saw with the thirty-byte heap: coalescing is critical. So why not design the allocator around making coalescing simple? That's the binary buddy allocator." | Term unveil: *binary buddy allocator* (on the name). |
| 2 | "Think of free memory as one big space of size two to the N. Here, sixty-four kilobytes." | 64KB bar `Create`s (out: #8). |
| 3 | "A request comes for seven kilobytes." | Chip `FadeIn` (out: #4). |
| 4 | "The allocator divides free space by two, again and again, until a block is just big enough. Sixty-four becomes two thirty-twos. Thirty-two becomes two sixteens. Sixteen becomes two eights. One more split would be too small. So the leftmost eight-kilobyte block goes to the user." | Each split: a copy of the parent bar splits into two halves that drop to the next row, with arrows (all out: #8). The leftmost 8KB fills coral 7/8 with a 1/8 hatched sliver (out: #8); the chip flies into it and `FadeOut`. |
| 5 | "It asked for seven and got eight." | Student → curious. The sliver pulses. |
| 6 | "Internal fragmentation. You can only hand out power-of-two blocks." | Professor → explaining. |
| 7 | "The beauty is in free. When the eight-kilobyte block comes back, the allocator checks its buddy, the other eight. Free? Merge into sixteen. Is that sixteen's buddy free? Merge into thirty-two. And so on, up the tree, until the whole space is restored or a buddy is in use." | The coral fill fades (freed). Buddy 8 glows; the two 8s merge upward into their 16 (bars fuse, row disappears); then 16+16 → 32; then 32+32 → 64 (rows and arrows `FadeOut` as they merge). |
| 8 | "And finding a buddy is cheap. The addresses of two buddies differ by a single bit, and which bit depends on the level in the tree." | Binary lines "0KB = 000000" and "8KB = 001000" write with the differing bit in `CPU_COLOR` (out: #8 end). Then the 64KB bar and the lines `FadeOut`. |

**Element ledger:**
| Element | In | Out | Exit |
|---|---|---|---|
| Docked term "binary buddy allocator" | #1 | + 2 s | fades by itself |
| 64KB bar | #2 | #8 | `FadeOut` |
| Request chip | #3 | #4 | `FadeOut` |
| Split rows + arrows, coral fill + sliver | #4 | #7 | fuse upward / `FadeOut` |
| Binary lines | #8 | #8 | `FadeOut` |

**Characters:** Student curious; Professor proud → explaining.
**Bridge:** "freed objects stay initialized" → "The second idea starts from what we saw with the thirty-byte heap."
**Ends with:** badge; crux strip; hosts in corner mode (Student curious, Professor explaining); empty center.
**Implementation notes:** Figure 17.8. Unveil while the screen is empty (#1), then the bar builds.

### S17 — Faster, bigger   (beats: B16) · ~0:25
**Purpose:** scaling: trees instead of lists; multiprocessor allocators; real allocators.
**Starts with:** badge; crux strip; hosts in corner mode (Student curious, Professor explaining); empty center.
**Layout:** left: a 4-node list (r 0.25) at (−3.0, 1.0) that morphs into a 7-node balanced tree centered (−3.0, 0.6). Right: three `CPU` chips (size 0.6)
at x = 1.0, 2.5, 4.0, y = 1.4, each with a small pool box (0.9 × 0.4, `MEM_COLOR`) under it at y = 0.5. Tags (mono 20): "Hoard", "jemalloc" at
(1.75, −0.3) and (3.6, −0.3); "glibc" at (−3.0, −0.9).

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "A big problem with many of these approaches is scaling. Searching a list is slow." | Term note: *scaling*. List `FadeIn`; a dot crawls along it (out: #2). |
| 2 | "So advanced allocators use fancier data structures: balanced binary trees, splay trees, partially-ordered trees." | List `ReplacementTransform`s into the tree (out: #4). |
| 3 | "And with many processors running many threads, a lot of work has gone into allocators that scale on multiprocessors. The book points to two: Hoard, and jemalloc." | CPUs + pools `FadeIn` (out: #4); the two tags write (out: #4). |
| 4 | "If you're curious about the real world, read how the glibc allocator works." | "glibc" tag writes under the tree; hold 0.8 s; then all `FadeOut`. |

**Element ledger:**
| Element | In | Out | Exit |
|---|---|---|---|
| List → tree | #1–#2 | #4 | `FadeOut` |
| CPUs + pools, tags | #3–#4 | #4 | `FadeOut` |
| Docked term "scaling" | #1 | + 2 s | fades by itself |

**Characters:** Student curious; Professor explaining.
**Bridge:** "which bit depends on the level in the tree" → "A big problem with many of these approaches is scaling."
**Ends with:** badge; crux strip; hosts in corner mode (Student curious, Professor explaining); empty center.

### S18 — The big picture   (beats: B17) · ~0:30
**Purpose:** mechanisms vs. policies; trade-offs depend on the workload.
**Starts with:** badge; crux strip; hosts in corner mode (Student curious, Professor explaining); empty center.
**Layout:** left column: `GearPair` (0.5) + "mechanism" (font 26) at (−3.0, 1.9); items (font 22) left-aligned at x = −4.4, y = 1.1, 0.5, −0.1, −0.7:
"splitting", "coalescing", "headers", "list inside free space". Right column: `Spotlight` (0.6) + "policy" at (3.0, 1.9); items at x = 1.6:
"best / worst fit", "first / next fit", "segregated lists, slabs", "buddy allocator". `Dial` (0.9) labelled "workload" at (0, −1.25).

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "Step back. Every allocator has two halves." | Both column headers `FadeIn`. |
| 2 | "The mechanisms: splitting, coalescing, headers, and a free list that lives inside the free space." | Left items write one per word. |
| 3 | "And the policies: best, worst, first and next fit, segregated lists and slabs, buddies." | Right items write. |
| 4 | "Each policy trades speed against wasted space, and none is best for every workload. The more you know about the workload, the better you can tune the allocator for it." | Dial `FadeIn`; its needle swings; right items highlight in turn as it moves. Professor → proud. Then everything `FadeOut`. |

**Element ledger:**
| Element | In | Out | Exit |
|---|---|---|---|
| Headers, items | #1–#3 | #4 | `FadeOut` |
| Dial | #4 | #4 | `FadeOut` |

**Characters:** Student curious; Professor explaining → proud.
**Bridge:** "read how the glibc allocator works" → "Step back."
**Ends with:** badge; crux strip; hosts in corner mode (Student curious, Professor proud); empty center.

### S19 — Recap   (beats: B18) · ~0:30
**Purpose:** five takeaways.
**Starts with:** badge; crux strip; hosts in corner mode (Student curious, Professor proud); empty center.
**Layout:** header "Recap" (`VIRT`, 34) at (−3.6, 2.2). Lines left-aligned at x = −4.8 (font 24), y = 1.5, 0.75, 0.0, −0.75, −1.5. Icons at x = 4.0.

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "So, today:" | Crux strip `FadeOut`. Hosts → neutral. Header writes (stays → hand-off). |
| 2 | "External fragmentation: enough free bytes in total, but no single chunk big enough." | "1. External fragmentation" + mini strip icon (free/used/free). |
| 3 | "The allocator tracks free chunks in a free list, splits them to serve requests, and coalesces them on free." | "2. Free list: split, coalesce" + two mini nodes merging glyph. |
| 4 | "A header before each chunk stores its size, so free needs only a pointer. The free list itself lives inside the free space." | "3. Headers; list inside free space" + mini header slab. |
| 5 | "Best, worst, first and next fit trade search time against fragmentation." | "4. Best / worst / first / next fit" + mini ring on a node. |
| 6 | "Segregated lists, slabs and buddies make common cases fast, or coalescing easy." | "5. Segregated lists, slabs, buddies" + mini buddy bars. Hold 1.5 s. |

**Element ledger:**
| Element | In | Out | Exit |
|---|---|---|---|
| Crux strip | S02 | #1 | `FadeOut` |
| Header, 5 lines, 5 icons | #1–#6 | stays → hand-off (out S20 #1) | — |

**Characters:** both neutral.
**Bridge:** "tune the allocator for it" → "So, today:" sums up.
**Ends with:** badge; hosts in corner mode (both neutral); recap header, five lines, five icons.

### S20 — Teaser: all the same size   (beats: B19) · ~0:25
**Purpose:** hook into 18: fixed-size pieces make free space easy (paging).
**Starts with:** badge; hosts in corner mode (both neutral); recap header, five lines, five icons.
**Layout:** dialogue mode. A row of six odd-sized blocks (total width 6.0, mixed coral / hatched) centered at (0, 1.5); it re-snaps into eight equal tiles
(0.7 each). A short list "free → 2 → 5 → 7" (mono 22) at (0, 0.6).

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "All this pain comes from chunks of different sizes, right?" | Recap `FadeOut`. Hosts glide to dialogue mode. Student → curious. Odd blocks `FadeIn` (out: #2 transform). |
| 2 | "Right. So what if every chunk were the same size? Chop memory into small, fixed-size pieces, keep a list of the free ones, and hand out the first." | Professor → happy. Blocks `Transform` into eight equal tiles (out: #4); the free list writes (out: #4); tile 2 turns coral. |
| 3 | "No holes, no fitting, no coalescing!" | Student → excited. |
| 4 | "That's the next episode: paging." | Professor → proud. Everything (tiles, list, hosts, badge) `FadeOut`. End card: `VIRT` dot + "Next: 18 · Introduction to Paging" (stays, episode end). Hold 2 s. |

**Element ledger:**
| Element | In | Out | Exit |
|---|---|---|---|
| Recap | S19 | #1 | `FadeOut` |
| Odd blocks → tiles | #1–#2 | #4 | `FadeOut` |
| Free list text | #2 | #4 | `FadeOut` |
| Hosts, badge | S01 | #4 | `FadeOut` |
| End card | #4 | stays (episode end) | — |

**Characters:** Student curious → excited; Professor happy → proud.
**Bridge:** the recap's "make common cases fast, or coalescing easy" → the Student: "All this pain comes from chunks of different sizes, right?"
**Ends with:** end card alone ("Next: 18 · Introduction to Paging").

## New assets needed
All in episode-17-owned files (names prefixed `Fs`/`fs_`/`Buddy` so nothing collides with 16/18–20):
- **`ostep_lib/props/p17_freelist.py`**
  - `FsListNode(top, bottom=None, radius=0.48, font_size=16)`: round `MEM_COLOR` node with one or two mono lines; `.retext(top, bottom)` animation.
  - `FsFreeList(entries, center, spacing, radius, font_size)`: `head` label + arrow, nodes, arrows, `NULL`. `entries` are tuples
    (`("addr 0", "len 10")`) or single strings (`"10"`). `.node(i)`, `.layout_for(entries)` → a new `FsFreeList` at the same center (for
    `ReplacementTransform` relayouts), `.set_entry(i, top, bottom)`, `.scan_dot(run_time)`, `.flash(i, color)`.
  - `fs_tie(node, point)`: thin dashed `DIM` line from a node to a heap cell.
  - `FsStrip30()`: the 30-byte strip (HeapRow n=30, cell 0.28, at its standard place) + ticks + region labels; `.hole_center(a, b)`.
  - `fs_scan_ring(radius)`: the `CPU_COLOR` policy ring.
- **`ostep_lib/props/p17_chunks.py`**
  - `FsHeaderSlab(fields, width, field_h)`: a grey slab with N mono fields; `.retext(i, text)`.
  - `FsChunkColumn(top, bottom, x, width)`: the column frame + hatched background; helpers to add a used chunk (header + coral body with dots)
    or a free header at a given y; `fs_ptr_arrow(label, y)` (left pointer); `fs_elbow(y_from, y_to, lane_x)` (next-link elbow arrow).
- **`ostep_lib/props/p17_buddy.py`**
  - `BuddyBar(width, label, height)`: hatched `MEM_COLOR` bar with a centered label; `.fill_used(frac, color)`.
  - `fs_slab_strip(n)`, `FsCacheRow(n, label)`: the segregated-list / slab cache cells.
- Reused, not copied: `HeapRow`, `heap_block`, `free_block`, `var_box`, `pointer_arrow` (p14), `CodeWalker` (p05), `Padlock` (p07),
  `KernelToken` (p06), `UserKernelBoundary`, `loop_arrow` (ov), `medal_glyph`, `bookmark_glyph`, `Dial` (p08), `GearPair`, `Spotlight`, `CPU` (core).

## Open questions
- **External fragmentation** is a Term note (callback): I assume 16 unveiled it. If not, S01 #7 becomes a Term unveil.
- **Crux lead-in** "So here's what we need to figure out:" replaces `say_crux`'s default "The crux:" (S02 #5).
- **S11's coalesced size** after freeing everything is shown as 4088 (the original single node); the book only says "the heap will be whole again".
- **S14** reorders the list by address (20, 10, 30) to show address-based ordering; the book only describes it in words.
- **S12** uses `malloc(50)` as the failing request and a mint 3-cell block after `sbrk`; the book gives no numbers there.
