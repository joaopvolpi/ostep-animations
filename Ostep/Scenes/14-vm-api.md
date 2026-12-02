# 14 — Interlude: Memory API · Scene breakdown
> Script: Ostep/Scripts/14-vm-api.md · Scenes: 18 · Est. duration: ~13:30

## Visual overview
- **Core visual: the memory desk.** One fixed workbench carries the whole episode (S02–S16): the
  address-space map from 13 (AS16) on the left, and two **zoom rows** of byte-cells pulled out of it
  with dashed zoom wedges: the **heap row** at the top (level with the map's heap region) and the
  **stack row** at the bottom (level with the map's stack region). Variables are small boxes in the
  stack row; `malloc()`'d blocks are colored runs of cells in the heap row; pointers are arrows from a
  stack box up to a heap block. Code sits on the right, a small terminal under it. Every error is
  *shown happening* on the same rows: a wild arrow into nothing, a byte spilling into the
  neighbour, a block nobody points at, two arrows into one block.
- **One idea per scene, then clean up.** Each scene removes its code, boxes, blocks and arrows before
  it ends (or hands them to the next scene only when that scene's first row uses them). Only the desk
  and the chrome cross scene cuts.
- **Key terms (Term unveil): *heap* (S04), *malloc()* (S05), *buffer overflow* (S09), *memory leak* (S11).**
  Term notes: *automatic memory* (S03), *sizeof()* (S05), *cast* (S05), *free()* (S07), *segmentation fault* (S08),
  *uninitialized read* (S10), *garbage collector* (S11), *dangling pointer*, *double free*, *invalid free* (S13),
  *break*, *anonymous region* (S15). (*Stack* was noted in 13; here it is only spoken.)
- **Crux:** S02, read aloud, docks at y = 3.0, stays to S17 #1.

### Persistent assignments
| Thing | Look / place |
|---|---|
| Section badge | `SectionBadge("14 · Memory API", VIRT)` at (−6.6, 3.6), S01 → S18 #3. |
| Hosts | `host_pair` corner mode S01–S17; dialogue mode in S18. |
| Map | `address_space_16kb(owner_color=COL["A"], addresses=False)` scaled 0.75 at (−4.6, 0.4) (x −5.2…−4.0, y −1.25…2.05). |
| Heap row | `HeapRow(n=12, cell=0.42)` centered on y = 1.5, cell 0 at x = −3.1 (cells to x = 1.73); hatched free cells; label "heap" (font 18, `DIM`) above its left end. |
| Stack row | `HeapRow(n=12, cell=0.42, label="stack")` on y = −1.06, same x; label "stack" under its left end. |
| Zoom wedges | Two dashed `DIM` lines from the map's heap region (right edge) to the heap row's left edge; same for the stack. |
| Code panel | `CodeWalker` (font 18) centered at (3.1, 0.45); at most 4.0 wide (x ∈ [1.1, 5.1]). |
| Terminal | `Terminal(3.2 × 0.9, font 18)` at (3.2, −0.95) when needed. |
| Error chip | `ErrorChip(n, name)` at (3.4, 2.15) (S08–S13). |
| Pointer variables | box in the stack row: coral `x` / `dst`, mint `y`, gold `p`. Pointer arrows match the box color. |
| Heap blocks | colored runs of heap-row cells (`heap_block`), same color as their pointer. |

- Props used: Terminal, CodeWalker, AS16 (p13), new heap helpers (p14), Padlock, KernelToken,
  `UserKernelBoundary`, Computer (S11), `magnifier_icon`, `ep_tag`, `tick_mark`, `x_mark`, CruxCard,
  TermHighlight, SectionBadge.

## Scenes

### S01 — "But it worked before!"   (beats: B01) · ~0:45
**Purpose:** cold open: a C program that "works" and then segfaults.
**Starts with:** empty (cut from 13's end card "Next: 14 · Interlude: Memory API").
**Layout:** Terminal 6.0 × 3.2 at (0.8, 0.85) (clear of the Student's bubble); ticks right of each output line.

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "Our student has written a C program. It compiles. No warnings." | Badge `Write`s (stays → hand-off). Hosts `FadeIn` in corner mode (stay → hand-off). Terminal `FadeIn` (stays; out #7) and types `gcc -o prog prog.c`. |
| 2 | "Run it once. Correct answer. Run it again. Correct answer. A third time. Correct again." | Three times: `./prog` types, `42` prints, a green tick pops right of it (ticks out: #4). |
| 3 | "See? It works." | Student → excited. |
| 4 | "Then they run it on a friend's laptop." | Ticks `FadeOut`; the terminal clears and its title becomes "friend's laptop"; `./prog` types. |
| 5 | "Segmentation fault. But it worked before! It must be the compiler. Or the operating system. Or the professor." | `Segmentation fault` prints in red; the terminal shakes. Student → frustrated; speech bubble "But it worked before!" (out: #6). |
| 6 | "It's almost always the code. And "it worked before" is the most famous last sentence in C." | Bubble removed. Professor → happy. |
| 7 | "Today we meet the part of C where those sentences get written: the memory you ask for yourself." | Terminal `FadeOut`. Professor → explaining. |

**Element ledger:**
| Element | In | Out | Exit |
|---|---|---|---|
| Badge, hosts | #1 | stays → hand-off | — |
| Terminal (+ lines) | #1 | #7 | `FadeOut` |
| Ticks ×3 | #2 | #4 | `FadeOut` |
| Bubble | #5 | #6 | `remove_bubble` |

**Characters:** Student neutral → excited → frustrated; Professor neutral → happy → explaining.
**Bridge:** 13 ended on "how a virtual address becomes a physical one" and a `malloc(?)` question; this opens on a program that uses `malloc` badly.
**Ends with:** badge; hosts in corner mode (Student frustrated, Professor explaining); empty center.

### S02 — The Crux   (beats: B02) · ~0:35
**Purpose:** the crux; set up the memory desk.
**Starts with:** badge; hosts in corner mode (Student frustrated, Professor explaining); empty center.
**Layout:** crux card (width 9.5) at (0, 0.4), then docks. Then the desk (see Persistent assignments).

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "So, the crux of this interlude: How do you allocate and manage memory?" | The crux card writes (`say_crux`). Student → curious. |
| 2 | "What interfaces are commonly used? What mistakes should be avoided?" | Subtitle fades in; the card docks to the strip (stays → hand-off). |
| 3 | "This is another interlude: a practical episode, real code, a real interface." | Professor → explaining. |
| 4 | "Last time we drew the address space: code, heap, stack." | The map `FadeIn` at (−4.6, 0.4) (stays → hand-off). |
| 5 | "Now we ask how a program actually *uses* the heap and the stack, and how it gets hurt." | Heap row and its wedges grow out of the map's heap region; then the stack row and its wedges out of the stack region (all stay → hand-off). |

**Element ledger:**
| Element | In | Out | Exit |
|---|---|---|---|
| Crux card → strip | #1 | stays → hand-off (out S17 #1) | — |
| Map | #4 | stays → hand-off | — |
| Heap row, stack row, wedges | #5 | stays → hand-off | — |

**Characters:** Student frustrated → curious; Professor explaining.
**Bridge:** "the memory you ask for yourself" → the crux names it.
**Ends with:** badge; crux strip "How do you allocate and manage memory?"; hosts in corner mode (Student curious, Professor explaining); the desk (map, heap row, stack row, wedges), all rows empty.
**Implementation notes:** the book's crux title is "How to allocate and manage memory"; card question = "How do you allocate and manage memory?", subtitle = the book's two questions. Script change: the B02 narration gains the read-aloud crux (rows 1–2).

### S03 — Stack: memory that cleans up after itself   (beats: B03) · ~0:55
**Purpose:** stack memory is automatic.
**Starts with:** badge; crux strip "How do you allocate and manage memory?"; hosts in corner mode (Student curious, Professor explaining); the desk (map, heap row, stack row, wedges), all rows empty.
**Layout:** code panel: `void func() {` / `    int x;` / `}`.

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "C programs use two kinds of memory. The first is the stack." | The stack row and the map's stack region `Indicate`. |
| 2 | "Say a function `func()` needs an integer, `x`. You just write `int x;`. That's it." | Code panel `FadeIn` (out: S04 #1); bar on line 2 (out: S04 #1). |
| 3 | "The compiler does the rest. When you call `func()`, it makes room for `x` on the stack." | A coral box "x" pops into stack cell 0 (out: #4). |
| 4 | "When you return, it takes that room back. You never asked, and you never give back." | Bar moves to line 3; the "x" box `FadeOut` with a small puff (puff in-and-out in this row). |
| 5 | "That's why the book calls it automatic memory: the allocations and deallocations are managed *implicitly*." | Term note: *automatic memory*. |
| 6 | "That sounds perfect. Why would I want anything else?" | Student → curious. |
| 7 | "Because of what "takes it back when you return" means. If you want some information to live *beyond* the call, you had better not leave it on the stack." | Professor → explaining. The "x" box pops in again and vanishes (in-and-out in this row). |

**Element ledger:**
| Element | In | Out | Exit |
|---|---|---|---|
| Code panel + bar | #2 | stays → hand-off (out S04 #1) | — |
| "x" box | #3 (and #7) | #4 (and #7) | `FadeOut` + puff |
| Docked term "automatic memory" | #5 | + 2 s | fades by itself |

**Characters:** Student curious; Professor explaining.
**Bridge:** the crux asks which interfaces; "C programs use two kinds of memory. The first is the stack."
**Ends with:** badge; crux strip; hosts in corner mode (Student curious, Professor explaining); the desk (rows empty); code panel `func()` with the bar on line 3.

### S04 — Heap: memory you manage   (beats: B04) · ~1:00
**Purpose:** the heap: explicit; one line puts a pointer on the stack and an int on the heap.
**Starts with:** badge; crux strip; hosts in corner mode (Student curious, Professor explaining); the desk (rows empty); code panel `func()` with the bar on line 3.
**Layout:** code panel: `void func() {` / `    int *x = malloc(sizeof(int));` / `}`.

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "For long-lived memory, there's the second kind. The heap." | Code panel and bar `FadeOut`. Term unveil: *heap*. |
| 2 | "Here, every allocation and every deallocation is handled *explicitly*, by you, the programmer." | Heap row `Indicate`s. |
| 3 | "That's a heavy responsibility. And, as the book says, certainly the cause of many bugs. But if you're careful, you can use it without too much trouble. Here's how you put an integer on the heap." | New code panel `FadeIn` (out: S05 #1). |
| 4 | "`int *x = malloc(sizeof(int))`." | Bar on line 2 (out: S05 #1). |
| 5 | "Look at what lives where. The declaration `int *x` is a pointer, and the compiler makes room for *that* on the stack." | Coral box "x" pops into stack cell 0 (out: S05 #1). |
| 6 | "The call to `malloc()` asks for space for an integer on the heap, and returns its address." | A 1-cell coral block appears in heap cell 0 (out: S05 #1); a coral arrow grows from "x" up to it (out: S05 #1). |
| 7 | "Upon success. On failure, it returns `NULL`." | A ghost "NULL" tag flashes beside the "x" box and fades in the same row. |
| 8 | "That address is then stored in the pointer, on the stack." | The arrow pulses (`Indicate`). |
| 9 | "So one line, two kinds of memory. The pointer lives on the stack, and the integer lives on the heap?" | Student → surprised. |
| 10 | "Exactly. And because of its explicit nature, the heap is the focus of the rest of this episode." | Professor → proud. |

**Element ledger:**
| Element | In | Out | Exit |
|---|---|---|---|
| S03 code + bar | S03 | #1 | `FadeOut` |
| New code + bar | #3, #4 | stays → hand-off (out S05 #1) | — |
| "x" box, heap block, arrow | #5, #6 | stays → hand-off (out S05 #1) | — |
| "NULL" tag | #7 | #7 | `FadeOut` |

**Characters:** Student curious → surprised; Professor explaining → proud.
**Bridge:** "you had better not leave it on the stack" → "For long-lived memory, there's the second kind."
**Ends with:** badge; crux strip; hosts in corner mode (Student surprised, Professor proud); the desk; code panel `int *x = malloc(sizeof(int));` with bar on line 2; "x" box in stack cell 0; 1-cell coral block in heap cell 0; arrow x → block.

### S05 — The malloc() call   (beats: B05) · ~1:05
**Purpose:** the `malloc()` signature; `sizeof()` at compile time; the cast.
**Starts with:** badge; crux strip; hosts in corner mode (Student surprised, Professor proud); the desk; code panel `int *x = malloc(sizeof(int));` with bar on line 2; "x" box in stack cell 0; 1-cell coral block in heap cell 0; arrow x → block.
**Layout:** man-page card (rounded rect 3.8 × 1.2, header "man malloc", mono lines `#include <stdlib.h>` / `void *malloc(size_t size);`) at the code spot (3.1, 0.45). Later the code panel: `double *d =` / `  (double *) malloc(sizeof(double));` (font 16).

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "`malloc()` is simple." | Code, bar, "x", block and arrow `FadeOut`. Term unveil: *malloc()*. |
| 2 | "You pass it a size, it either gives you a pointer to the new space, or fails and returns `NULL`." | Professor → explaining. |
| 3 | "Run `man malloc` and you'll see the signature: it takes a `size_t`, and returns a `void` pointer." | Man-page card `FadeIn` (out: #5); `size_t` and `void *` underline in turn (underlines out: #4). |
| 4 | "You include `stdlib.h`. In truth you don't even need to: the C library links in by default. The header just lets the compiler check that you call it correctly." | Underlines `FadeOut`; the include line `Indicate`s. |
| 5 | "Now, nobody types a raw number like ten. That's considered poor form. Instead, we use `sizeof()`." | Man card `FadeOut`. The `double` code panel `FadeIn` (stays → hand-off; out S06 #1). Term note: *sizeof()*. |
| 6 | "To make room for a double, `malloc(sizeof(double))`." | A yellow ring (`SurroundingRectangle`) around `sizeof(double)` (out: #7). |
| 7 | "The compiler turns that into eight at compile time. Which is why `sizeof()` is an *operator*, not a function call." | Ring `FadeOut`; a tag "= 8, at compile time" (font 18) under the panel (out: #8). |
| 8 | "And what's that `(double *)` in front of `malloc`?" | Tag `FadeOut`. Student → confused. |
| 9 | "A cast. `malloc()` returns a `void` pointer: "here is an address, you decide what it means". The cast just tells readers, and the compiler, "yes, I know what I'm doing". It isn't needed for correctness." | Term note: *cast* (on "A cast"). An underline under `(double *)` (out: S06 #1) and a tag "reassurance only" under the panel (out: S06 #1). |

**Element ledger:**
| Element | In | Out | Exit |
|---|---|---|---|
| S04 code, bar, box, block, arrow | S04 | #1 | `FadeOut` |
| Man card + underlines | #3 | #5 (underlines #4) | `FadeOut` |
| `double` code panel | #5 | stays → hand-off (out S06 #1) | — |
| Ring | #6 | #7 | `FadeOut` |
| "= 8" tag | #7 | #8 | `FadeOut` |
| Cast underline + "reassurance only" | #9 | stays → hand-off (out S06 #1) | — |
| Docked terms (sizeof(), cast) | #5, #9 | + 2 s | fade by themselves |

**Characters:** Student surprised → confused; Professor proud → explaining.
**Bridge:** "the heap is the focus of the rest of this episode" → its main tool: "`malloc()` is simple."
**Ends with:** badge; crux strip; hosts in corner mode (Student confused, Professor explaining); the desk (rows empty); `double` code panel with the cast underline and the "reassurance only" tag.
**Implementation notes:** the book's Tip "When in doubt, try it out" has no narration, so it is not shown.

### S06 — sizeof() can fool you   (beats: B06) · ~1:15
**Purpose:** `sizeof` measures the type: a pointer is 8; an array is 40; strings need `strlen + 1`.
**Starts with:** badge; crux strip; hosts in corner mode (Student confused, Professor explaining); the desk (rows empty); `double` code panel with the cast underline and the "reassurance only" tag.
**Layout:** code panel (two lines each case); Terminal at (3.2, −0.95).

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "Careful. `sizeof()` is not always the number you expect." | Code panel, underline and tag `FadeOut`. |
| 2 | "Look at this. We allocate space for an array of ten integers. Fine." | Code `int *x = malloc(10 * sizeof(int));` / `printf("%d\n", sizeof(x));` `FadeIn` (out: #7). Coral "x" box in stack cell 0, a 10-cell coral block in heap cells 0–9, arrow x → block (all out: #7). |
| 3 | "Then we print `sizeof(x)`." | Bar on line 2 (out: #7). Terminal `FadeIn` (out: #8). |
| 4 | "Four. Or eight on a 64-bit machine. Not forty." | Terminal prints `8`. |
| 5 | "What? I asked for ten integers!" | Student → surprised. |
| 6 | "But `sizeof()` doesn't know that. It looks at the type of `x`. And `x` is a *pointer*, and a pointer is four or eight bytes, no matter how much it points at. It's the size of the arrow, not of the thing the arrow points to." | Professor → explaining. A brace under the "x" box with "8 bytes" (font 18) (out: #7). |
| 7 | "Contrast that with `int x[10]`. Here the compiler *can* see that you have ten integers, so `sizeof(x)` gives forty." | Brace, box, block, arrow, bar and code `FadeOut`. Code `int x[10];` / `printf("%d\n", sizeof(x));` `FadeIn` (out: #8); ten coral cells fill stack cells 0–9 (out: #8); a brace under all ten with "40 bytes" (out: #8); the terminal prints `40`. |
| 8 | "One more trap: strings. To copy a string, don't use `sizeof()`. Use `malloc(strlen(s) + 1)`." | Code, stack cells, brace and terminal `FadeOut`. Code `char *t = malloc(strlen(s) + 1);` `FadeIn` (stays → hand-off; out S07 #1). A 6-cell gold block in heap cells 0–5 with "h e l l o \0" (stays → hand-off; out S07 #1). |
| 9 | "The plus one is for the end-of-string character. Forget it, and you'll be one byte short. Remember that: we'll meet it again." | The `\0` cell glows; a "+1" tag above it (stays → hand-off; out S07 #1). |

**Element ledger:**
| Element | In | Out | Exit |
|---|---|---|---|
| S05 code, underline, tag | S05 | #1 | `FadeOut` |
| Pointer case (code, bar, box, block, arrow, brace) | #2–#6 | #7 | `FadeOut` |
| Terminal | #3 | #8 | `FadeOut` |
| Array case (code, stack cells, brace) | #7 | #8 | `FadeOut` |
| String code, "hello\0" block, "+1" tag | #8, #9 | stays → hand-off (out S07 #1) | — |

**Characters:** Student confused → surprised; Professor explaining.
**Bridge:** the cast is "not needed"; "Careful. `sizeof()` is not always the number you expect."
**Ends with:** badge; crux strip; hosts in corner mode (Student surprised, Professor explaining); the desk; string code panel; gold "hello\0" block in heap cells 0–5 with a "+1" tag over the `\0` cell.

### S07 — free(): the hard part   (beats: B07) · ~0:50
**Purpose:** `free()` takes just the pointer; the library remembers the size.
**Starts with:** badge; crux strip; hosts in corner mode (Student surprised, Professor explaining); the desk; string code panel; gold "hello\0" block in heap cells 0–5 with a "+1" tag over the `\0` cell.
**Layout:** code panel `int *x = malloc(10 * sizeof(int));` / `...` / `free(x);`.

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "It turns out that allocating is the *easy* part. Knowing when, how, and even *if* to free memory is the hard part." | String code, block and tag `FadeOut`. Professor → explaining. |
| 2 | "To release heap memory you no longer use, call `free()` with the pointer `malloc()` gave you." | Term note: *free()*. Code panel `FadeIn` (out: #5). Coral "x" box in stack cell 0, 10-cell coral block in heap cells 0–9, arrow (all out: #5). |
| 3 | "That's all it takes: one argument." | Bar on line 3 (out: #5). |
| 4 | "Wait. How does it know how much to free? I didn't tell it the size." | Student → curious. |
| 5 | "You didn't. The allocation library keeps track of the size of each region itself. All you have to do is hand the pointer back." | Professor → thinking. A small size tag "40" pops under the block's right end (in-and-out: fades with the block). Then `free_block`: the block and its tag fade back to free cells; arrow, "x" box, bar and code `FadeOut`. |

**Element ledger:**
| Element | In | Out | Exit |
|---|---|---|---|
| S06 string code, block, tag | S06 | #1 | `FadeOut` |
| Docked term "free()" | #2 | + 2 s | fades by itself |
| Code, bar, "x" box, block, arrow | #2, #3 | #5 | `free_block` / `FadeOut` |
| Size tag "40" | #5 | #5 | fades with the block |

**Characters:** Student surprised → curious; Professor explaining → thinking.
**Bridge:** "Remember that: we'll meet it again" → "It turns out that allocating is the *easy* part."
**Ends with:** badge; crux strip; hosts in corner mode (Student curious, Professor thinking); the desk, rows empty.

### S08 — Error 1: forgetting to allocate   (beats: B08) · ~1:15
**Purpose:** a pointer that points nowhere; segfault; the fix.
**Starts with:** badge; crux strip; hosts in corner mode (Student curious, Professor thinking); the desk, rows empty.
**Layout:** code panel `char *src = "hello";` / `char *dst;` / `strcpy(dst, src);`. Error chip at (3.4, 2.15). Terminal at (3.2, −0.95).

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "Now we get to the part you'll get to know well: what goes wrong. Memory errors compile and run with hardly a peep from the compiler." | Professor → worried. |
| 2 | "Compiling is necessary to build a C program. It is far from sufficient." | Student → neutral. |
| 3 | "The first mistake: forgetting to allocate." | Error chip "1 · forgot to allocate" `FadeIn` (stays → hand-off; swapped in S09 #1). |
| 4 | "Many routines expect memory to exist before you call them. `strcpy(dst, src)` copies a string to a destination pointer." | Code panel `FadeIn` (out: S09 #1). |
| 5 | "Here, `src` is `"hello"`, and `dst` is declared as a `char` pointer, and... nothing else." | Bar on line 2 (out: S09 #1). Coral "dst" box in stack cell 0; a red dashed arrow from it to an empty spot between the rows at (−0.6, 0.2) with a "?" (arrow and "?" out: #8). |
| 6 | "Where does `dst` point? Nowhere you own. The copy writes into the void, and the program dies with a segmentation fault." | Bar to line 3. Letters "h e l l o" fly along the red arrow and vanish at its end (in-and-out). Terminal `FadeIn` (out: #8) and prints `Segmentation fault` in red. Term note: *segmentation fault* (on the words). |
| 7 | "Which the book translates, loosely, as: *you did something wrong with memory and I am angry.*" | The terminal shakes. Student → sad. |
| 8 | "The fix: allocate first. `malloc(strlen(src) + 1)`, then copy. Or use `strdup()` and let the library do both." | Red arrow, "?" and terminal `FadeOut`. Code line 2 becomes `char *dst = malloc(strlen(src) + 1);`. A 6-cell coral block in heap cells 0–5 and a solid arrow dst → block (out: S09 #1); "h e l l o \0" fill it; a green tick right of the block (out: S09 #1). |
| 9 | "And remember our student: *it compiled, or it ran once, does not mean it is correct.*" | Professor → worried. |

**Element ledger:**
| Element | In | Out | Exit |
|---|---|---|---|
| Error chip | #3 | stays → hand-off (swapped in S09 #1) | — |
| Code + bar | #4, #5 | stays → hand-off (out S09 #1) | — |
| "dst" box | #5 | stays → hand-off (out S09 #1) | — |
| Red dashed arrow + "?" | #5 | #8 | `FadeOut` |
| Flying letters | #6 | #6 | `FadeOut` at the arrow's end |
| Terminal | #6 | #8 | `FadeOut` |
| Docked term "segmentation fault" | #6 | + 2 s | fades by itself |
| Block "hello\0", arrow, tick | #8 | stays → hand-off (out S09 #1) | — |

**Characters:** Professor thinking → worried; Student curious → neutral → sad.
**Bridge:** "All you have to do is hand the pointer back" → "Now we get to the part you'll get to know well: what goes wrong."
**Ends with:** badge; crux strip; hosts in corner mode (Student sad, Professor worried); the desk; error chip "1 · forgot to allocate"; fixed code with bar on line 3; "dst" box; coral "hello\0" block in heap 0–5 with arrow and tick.

### S09 — Error 2: not enough memory   (beats: B09) · ~1:00
**Purpose:** one byte short: a **buffer overflow**, and why it often "works".
**Starts with:** badge; crux strip; hosts in corner mode (Student sad, Professor worried); the desk; error chip "1 · forgot to allocate"; fixed code with bar on line 3; "dst" box; coral "hello\0" block in heap 0–5 with arrow and tick.
**Layout:** code `char *dst = malloc(strlen(src));` / `strcpy(dst, src);`. A mint 5-cell block (dst) in heap 0–4, a gold 2-cell neighbour block in heap 5–6 holding "7", "3". Three outcome tags (font 18), left-aligned at x = −1.6, stacked at y = 0.75, 0.3, −0.15 in the band between the rows.

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "Close cousin: allocating *almost* enough. Remember the plus one?" | Code, bar, block, arrow, tick and "dst" box `FadeOut`. Chip swaps to "2 · not enough memory" (stays → hand-off). |
| 2 | "Leave it out, and `dst` is one byte too small." | New code `FadeIn` (out: S10 #1). Mint "dst" box in stack 0, mint 5-cell block in heap 0–4, arrow (out: S10 #1); the gold neighbour block in heap 5–6 with "7", "3" (out: S10 #1). |
| 3 | "The copy runs one byte past the end." | Bar on line 2 (out: S10 #1). "h e l l o" fill the five cells; "\0" lands on heap cell 5, replacing the neighbour's "7" in red. |
| 4 | "This is called a buffer overflow." | Term unveil: *buffer overflow*. |
| 5 | "And that crashes right away, right?" | Student → excited. |
| 6 | "Sometimes. That's the nasty part. Depending on how `malloc()` is implemented, the program often runs seemingly fine." | Professor → worried. |
| 7 | "The byte might land in the padding the library added." | Tag 1 "padding: harmless" (`DIM`) `FadeIn` (out: S10 #1). |
| 8 | "Or on a variable nobody uses any more." | Tag 2 "unused variable" (`DIM`) (out: S10 #1). |
| 9 | "Or on a variable that *is* in use." | Tag 3 "live variable!" in red (out: S10 #1); the red cell flickers. |
| 10 | "In the best cases, an overflow is harmless. In others, it is the root of many security vulnerabilities." | An open red `Padlock` (0.3) pops right of tag 3 (out: S10 #1). |
| 11 | "And here's the lesson again: even though it ran correctly once, it doesn't mean it's correct." | Student → sad. |

**Element ledger:**
| Element | In | Out | Exit |
|---|---|---|---|
| S08 code, bar, box, block, arrow, tick | S08 | #1 | `FadeOut` |
| Error chip (now 2) | S08 | stays → hand-off | `Transform` in #1 |
| Code + bar, mint box, block, arrow, neighbour | #2, #3 | stays → hand-off (out S10 #1) | — |
| Outcome tags ×3, padlock | #7–#10 | stays → hand-off (out S10 #1) | — |

**Characters:** Student sad → excited → sad; Professor worried.
**Bridge:** "does not mean it is correct" → "Close cousin: allocating almost enough."
**Ends with:** badge; crux strip; hosts in corner mode (Student sad, Professor worried); the desk; chip "2 · not enough memory"; overflow code with bar on line 2; mint "dst" box + "hello" block + arrow; gold neighbour with a red "\0" in heap cell 5; three outcome tags and the open padlock.

### S10 — Error 3: uninitialized memory   (beats: B10) · ~0:35
**Purpose:** reading memory you never wrote.
**Starts with:** badge; crux strip; hosts in corner mode (Student sad, Professor worried); the desk; chip "2 · not enough memory"; overflow code with bar on line 2; mint "dst" box + "hello" block + arrow; gold neighbour with a red "\0" in heap cell 5; three outcome tags and the open padlock.
**Layout:** code `int *p = malloc(4 * sizeof(int));` / `printf("%d\n", p[0]);`. Gold "p" box in stack 0; a gold 4-cell block in heap 0–3 with ghost hex "7f", "3a", "00", "c1" (`DIM`). Terminal at (3.2, −0.95).

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "Third: you call `malloc()` correctly, but forget to put values in." | Every S09 piece except the chip `FadeOut`. Chip swaps to "3 · uninitialized read" (stays → hand-off). Code `FadeIn`, "p" box, block with ghost digits, arrow (all out: #3). |
| 2 | "Later, the program does an uninitialized read: it reads whatever happened to be on the heap." | Term note: *uninitialized read*. Bar on line 2 (out: #3). Terminal `FadeIn` (out: #3); a copy of "7f" flies from heap cell 0 to the terminal, which prints `32570`. |
| 3 | "If you're lucky, it's zero. If you're not, it's something random, and harmful." | The terminal prints `-1164` on a second run. Then code, bar, box, block, arrow and terminal `FadeOut`. |

**Element ledger:**
| Element | In | Out | Exit |
|---|---|---|---|
| S09 pieces (not the chip) | S09 | #1 | `FadeOut` |
| Chip (now 3) | S08 | stays → hand-off | `Transform` in #1 |
| Code, bar, box, block, arrow, terminal | #1, #2 | #3 | `FadeOut` |
| Docked term "uninitialized read" | #2 | + 2 s | fades by itself |

**Characters:** Professor worried → explaining; Student sad → confused.
**Bridge:** "it doesn't mean it's correct" → "Third: …"
**Ends with:** badge; crux strip; hosts in corner mode (Student confused, Professor explaining); the desk, rows empty; chip "3 · uninitialized read".

### S11 — Error 4: the memory leak   (beats: B11, first half) · ~0:55
**Purpose:** forgetting to free; garbage collectors help but can't free what you still reference.
**Starts with:** badge; crux strip; hosts in corner mode (Student confused, Professor explaining); the desk, rows empty; chip "3 · uninitialized read".
**Layout:** code `while (1) {` / `    char *p = malloc(1024);` / `}`. Gold "p" box in stack 0. Leaked blocks: 2-cell gold blocks at heap 0–1, 2–3, … 10–11. A small `Computer` (scale 0.45) at (3.4, −1.0) (in place of the terminal). Broom (`GarbageCollector`) enters from the heap row's left.

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "Fourth: forgetting to free. That's a memory leak." | Chip swaps to "4 · forgot to free" (stays → hand-off). Term unveil: *memory leak*. |
| 2 | "For a long-running program, like a web server, slow leaking eventually uses everything up. Then it must be restarted." | Code `FadeIn` (out: S12 #1); "p" box (out: S12 #2). Loop ×6: a 2-cell block appears, "p"'s arrow jumps to it, the old block greys out (stays, nobody points at it). Computer `FadeIn` (out: S12 #1) idle → overwhelmed when the row is full. |
| 3 | "But what about languages with a garbage collector? Don't they take care of this?" | Student → curious. |
| 4 | "Many newer languages do support automatic memory management: you ask for an object with something like `new`, but never free it." | Professor → explaining. |
| 5 | "A garbage collector runs, finds what has no references left, and frees it." | Term note: *garbage collector*. The broom sweeps along the heap row; the five grey blocks `free_block` (fade to free); the last block (still pointed at by "p") stays. Broom exits right (`FadeOut`). Computer → idle. |
| 6 | "But note: if you still hold a reference to something, no collector will ever free it. So leaks remain a problem even in modern languages." | The live block and its arrow pulse. |

**Element ledger:**
| Element | In | Out | Exit |
|---|---|---|---|
| Chip (now 4) | S08 | stays → hand-off | `Transform` in #1 |
| Code | #2 | stays → hand-off (out S12 #1) | — |
| "p" box + arrow + live block | #2 | stays → hand-off (out S12 #2) | — |
| Grey leaked blocks ×5 | #2 | #5 | `free_block` |
| Computer | #2 | stays → hand-off (out S12 #1) | — |
| Broom | #5 | #5 | `FadeOut` |
| Docked term "garbage collector" | #5 | + 2 s | fades by itself |

**Characters:** Student confused → curious; Professor explaining.
**Bridge:** "something random, and harmful" → "Fourth: forgetting to free."
**Ends with:** badge; crux strip; hosts in corner mode (Student curious, Professor explaining); the desk; chip "4 · forgot to free"; loop code; "p" box with its arrow to the live 2-cell block in heap 10–11; Computer (idle) at (3.4, −1.0).

### S12 — When the process exits   (beats: B11, second half) · ~0:40
**Purpose:** the OS reclaims everything at exit; two levels of memory management.
**Starts with:** badge; crux strip; hosts in corner mode (Student curious, Professor explaining); the desk; chip "4 · forgot to free"; loop code; "p" box with its arrow to the live 2-cell block in heap 10–11; Computer (idle) at (3.4, −1.0).
**Layout:** two level tags (font 18) in the band between the rows: "level 1: the OS" at (−2.2, 0.25) and "level 2: malloc / free" at (0.6, 0.25). A red `KernelToken` (scale 0.5) hops onto the map's top.

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "And in C? My little program never frees anything and it's fine." | Code and Computer `FadeOut`. Student → confused. Four grey 2-cell leaked blocks reappear in heap 0–7 (out: #2). |
| 2 | "For a short-lived program, that can be reasonable. When the process dies, the OS takes back *all* of its pages: code, stack, and heap. Nothing is lost for good." | Professor → neutral. A red `KernelToken` "OS" hops onto the map's top (out: #4); every block, the "p" box and arrow `FadeOut` together; the map flashes. |
| 3 | "There are two levels of management: the OS hands memory to processes and takes it back when they exit. The second level lives *inside* each process, in `malloc()` and `free()`." | Tag "level 1: the OS" (out: #4), then tag "level 2: malloc / free" (out: #4). |
| 4 | "Still, make freeing a habit. Good habits are what protect you in the long-running program." | Professor → worried. Tags and the OS token `FadeOut`. |

**Element ledger:**
| Element | In | Out | Exit |
|---|---|---|---|
| Code, Computer | S11 | #1 | `FadeOut` |
| Re-leaked blocks | #1 | #2 | `FadeOut` |
| "p" box, arrow, live block | S11 | #2 | `FadeOut` |
| OS token | #2 | #4 | `FadeOut` |
| Level tags ×2 | #3 | #4 | `FadeOut` |

**Characters:** Student curious → confused; Professor explaining → neutral → worried.
**Bridge:** "leaks remain a problem even in modern languages" → "And in C?"
**Ends with:** badge; crux strip; hosts in corner mode (Student confused, Professor worried); the desk, rows empty; chip "4 · forgot to free".
**Implementation notes:** the book's aside "Why no memory is leaked once your process exits" is told by rows 2–3; no card (it would cover the desk).

### S13 — Errors 5, 6, 7: freeing wrongly   (beats: B12) · ~1:10
**Purpose:** dangling pointer, double free, invalid free, each shown on the heap row.
**Starts with:** badge; crux strip; hosts in corner mode (Student confused, Professor worried); the desk, rows empty; chip "4 · forgot to free".
**Layout:** code panel per case (2–3 lines). Coral "x" box in stack 0, mint "y" box in stack 2. Blocks in heap 0–3.

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "Fifth: freeing too early. You call `free()`, and then keep using the pointer." | Chip → "5 · dangling pointer". Code `free(x);` / `y = malloc(16);` / `*x = 7;` `FadeIn` (out: #4). "x" box, coral 4-cell block, arrow (out: #4). Bar on line 1 (out: #4): `free_block` frees the block; x's arrow turns dashed. |
| 2 | "That's a dangling pointer. It still holds the old address, but the memory is no longer yours." | Term note: *dangling pointer*. The dashed arrow pulses. |
| 3 | "The next use might crash. Or, if you call `malloc()` again, the library may hand that same memory to someone else, and now two parts of your program are scribbling on each other." | Bar to line 2: "y" box and a mint 4-cell block appear on the same cells, mint arrow (out: #4). Bar to line 3: the cells flicker coral/mint, a red "7" lands in cell 0. |
| 4 | "Sixth: freeing twice. A double free." | Case 5 (code, bar, boxes, block, arrows, "7") `FadeOut`. Chip → "6 · double free". Term note: *double free*. Code `free(x);` / `free(x);` `FadeIn` (out: #6); "x" box, coral block, arrow (out: #6). Bar line 1 → `free_block`. |
| 5 | "The result is undefined. The allocation library may get confused and do all sorts of weird things. Crashes are the common outcome." | Bar line 2: a red crack zigzag over heap cells 0–3 (out: #6). |
| 6 | "Seventh: calling `free()` incorrectly. `free()` expects a pointer that `malloc()` gave you." | Case 6 `FadeOut`. Chip → "7 · invalid free". Code `int *x = malloc(16);` / `free(x + 2);` `FadeIn` (out: #9); "x" box, coral block, arrow to cell 0 (out: #9); a second arrow labeled "x+2" to cell 2 (out: #9). |
| 7 | "Anything else, and bad things happen. That's an invalid free." | Term note: *invalid free*. Bar on line 2 (out: #9); the "x+2" arrow bounces back with a red `x_mark` (out: #9). |
| 8 | "So that's seven ways to hurt myself with two functions." | Student → frustrated. |
| 9 | "Seven ways. And you've heard all of them now." | Professor → happy. Case 7 and the chip `FadeOut`. |

**Element ledger:**
| Element | In | Out | Exit |
|---|---|---|---|
| Chip (5 → 6 → 7) | S08 | #9 | `Transform`s, then `FadeOut` |
| Case 5 (code, bar, boxes, blocks, arrows, "7") | #1–#3 | #4 | `FadeOut` |
| Case 6 (code, bar, box, block, arrow, crack) | #4, #5 | #6 | `FadeOut` |
| Case 7 (code, bar, box, block, arrows, x) | #6, #7 | #9 | `FadeOut` |
| Docked terms ×3 | #2, #4, #7 | + 2 s | fade by themselves |

**Characters:** Student confused → frustrated; Professor worried → happy.
**Bridge:** "make freeing a habit" → the ways freeing itself goes wrong: "Fifth: freeing too early."
**Ends with:** badge; crux strip; hosts in corner mode (Student frustrated, Professor happy); the desk, rows empty.

### S14 — The tools   (beats: B13) · ~0:20
**Purpose:** valgrind and Purify find these errors.
**Starts with:** badge; crux strip; hosts in corner mode (Student frustrated, Professor happy); the desk, rows empty.
**Layout:** Terminal 4.6 × 1.6 at (−0.7, 0.2), between the two rows. `magnifier_icon` (0.5) right of it.

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "Because mistakes are so common, a whole ecosystem of tools exists to catch them." | Terminal `FadeIn` (out: #3); `valgrind ./prog` types. |
| 2 | "**Purify** and **valgrind** are two excellent ones." | Lines print: "Invalid write of size 1", "definitely lost: 1,024 bytes". The magnifier slides along the lines (out: #3). |
| 3 | "Once you get used to them, you'll wonder how you survived without them." | Student → excited. Terminal and magnifier `FadeOut`. |

**Element ledger:**
| Element | In | Out | Exit |
|---|---|---|---|
| Terminal | #1 | #3 | `FadeOut` |
| Magnifier | #2 | #3 | `FadeOut` |

**Characters:** Student frustrated → excited; Professor happy.
**Bridge:** "you've heard all of them now" → "a whole ecosystem of tools exists to catch them."
**Ends with:** badge; crux strip; hosts in corner mode (Student excited, Professor happy); the desk, rows empty.

### S15 — Under the hood: brk and mmap   (beats: B14) · ~1:10
**Purpose:** `malloc`/`free` are library calls built on `brk`/`sbrk` and `mmap()`.
**Starts with:** badge; crux strip; hosts in corner mode (Student excited, Professor happy); the desk, rows empty.
**Layout:** the stack row and its wedges leave. A `UserKernelBoundary` at y = −1.3, x ∈ [−4.6, 4.4] ("user" above, "kernel" below, labels at its left end). An "OS" box (`KERNEL_COLOR`, 1.4 × 0.5) at (0, −2.0). A dashed rounded "library" box around the heap row with the label "malloc / free (library)" (font 18) under it at y = 1.0. A **break marker** (thin vertical `CPU_COLOR` line + "break" label above it) at the heap row's cell boundary 6. An "anonymous" region: a 4-cell lilac strip at (−1.9, −0.2) labeled "mmap(): anonymous" under it.

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "You might have noticed we never mentioned *system calls*." | Stack row, its label and wedges `FadeOut` (back in S16 #1). The boundary draws and the OS box `FadeIn` (both out: S16 #1). |
| 2 | "That's because `malloc()` and `free()` aren't system calls. They're *library* calls." | Library box and label `FadeIn` around the heap row (out: S16 #1). Heap cells 0–5 fill with three small blocks (coral, mint, gold) (out: S16 #1). |
| 3 | "The library manages space inside your virtual address space, but it is itself built on system calls that ask the OS for more memory, or hand some back." | A request arrow from the library box down across the boundary to the OS box and a reply arrow back up (both in-and-out in this row; the boundary flashes as each crosses). |
| 4 | "One is `brk`. It changes the location of the end of the heap, called the **break**." | Term note: *break*. Break marker `FadeIn` at boundary 6 (out: S16 #1). |
| 5 | "Give it a new address, and the heap grows, or shrinks." | A chip "brk(addr)" travels from the library box to the OS and back (in-and-out). The marker slides to 9 (cells 6–8 turn from hatched to plain heap), then back to 7. |
| 6 | "A cousin, `sbrk`, takes an increment instead. You should never call either yourself: let the library do it, or you'll make something go horribly wrong." | A chip "sbrk(+n)" makes the same trip (in-and-out). Professor → worried. |
| 7 | "There's another way to get memory from the OS: `mmap()`." | The lilac anonymous strip grows out of the OS box up to (−1.9, −0.2) (out: S16 #1). |
| 8 | "It can create an **anonymous** region inside your program, one that isn't tied to any file, but to swap space, something we'll see later. You can then treat it like a heap and manage it." | Term note: *anonymous region*. Its label writes under it (out: S16 #1). |
| 9 | "So when I call `malloc()`, the OS isn't even involved?" | Student → curious. |
| 10 | "Often not. The library hands out pieces of what it already has, and only asks the OS when it runs out." | Professor → explaining. A new mint block appears inside the library's own cells (cells 7–8) with no trip to the OS. |

**Element ledger:**
| Element | In | Out | Exit |
|---|---|---|---|
| Stack row + label + wedges | S02 | #1 | `FadeOut` (rebuilt in S16 #1) |
| Boundary, OS box | #1 | stays → hand-off (out S16 #1) | — |
| Library box + label | #2 | stays → hand-off (out S16 #1) | — |
| Heap blocks (incl. #10's) | #2, #10 | stays → hand-off (out S16 #1) | — |
| Request/reply arrows, brk/sbrk chips | #3, #5, #6 | same row | `FadeOut` |
| Break marker | #4 | stays → hand-off (out S16 #1) | — |
| Anonymous strip + label | #7, #8 | stays → hand-off (out S16 #1) | — |
| Docked terms (break, anonymous region) | #4, #8 | + 2 s | fade by themselves |

**Characters:** Student excited → curious; Professor happy → worried → explaining.
**Bridge:** "how you survived without them" → "You might have noticed we never mentioned system calls."
**Ends with:** badge; crux strip; hosts in corner mode (Student curious, Professor explaining); map, heap row + its wedges (stack row gone); boundary and OS box; library box and label; heap blocks in cells 0–5 and 7–8; break marker at boundary 9; anonymous strip with its label.
**Implementation notes:** the marker ends at 9 because #10's block sits in 7–8 (inside the grown heap). The boundary is short (x ∈ [−4.6, 4.4]) so it never touches the hosts.

### S16 — calloc() and realloc()   (beats: B15) · ~0:35
**Purpose:** the two cousins.
**Starts with:** badge; crux strip; hosts in corner mode (Student curious, Professor explaining); map, heap row + its wedges (stack row gone); boundary and OS box; library box and label; heap blocks in cells 0–5 and 7–8; break marker at boundary 9; anonymous strip with its label.
**Layout:** desk back to normal. Code panel `int *a = calloc(4, sizeof(int));` / `a = realloc(a, 8 * sizeof(int));` (font 16).

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "A couple more calls, briefly. `calloc()` allocates *and* zeroes the memory before it returns, which prevents the uninitialized reads we saw earlier." | Boundary, OS box, library box + label, heap blocks, marker and anonymous strip `FadeOut`; the stack row, its label and wedges `FadeIn`. Code `FadeIn` (out: #3), bar line 1 (out: #3). Coral "a" box in stack 0; a coral 3-cell block in heap 0–2 with "0 0 0"; arrow (box and arrow out: #3; block out: #2). A gold neighbour block in heap 3–4 (out: #3). |
| 2 | "And `realloc()` is for when your array needs to grow: it makes a new, larger region, copies the old one into it, and returns a pointer to the new region." | Bar to line 2. A coral 6-cell block appears in heap 5–10 (out: #3); the three "0"s fly across into it; the old block `free_block`s (gone in this row); the arrow swings to the new block. |
| 3 | (pause 0.5 s) | Code, bar, "a" box, arrow, new block and neighbour `FadeOut`. |

**Element ledger:**
| Element | In | Out | Exit |
|---|---|---|---|
| S15 under-the-hood pieces | S15 | #1 | `FadeOut` |
| Stack row + label + wedges | #1 | stays → hand-off | — |
| Code + bar | #1 | #3 | `FadeOut` |
| "a" box, arrow, neighbour | #1 | #3 | `FadeOut` |
| Old 3-cell block | #1 | #2 | `free_block` |
| New 6-cell block | #2 | #3 | `FadeOut` |

**Characters:** Student curious; Professor explaining.
**Bridge:** "only asks the OS when it runs out" → "A couple more calls, briefly."
**Ends with:** badge; crux strip; hosts in corner mode (Student curious, Professor explaining); the desk, rows empty.

### S17 — Recap   (beats: B16) · ~0:40
**Purpose:** four takeaways.
**Starts with:** badge; crux strip; hosts in corner mode (Student curious, Professor explaining); the desk, rows empty.
**Layout:** header "Recap" (`VIRT`, 34) at (−3.6, 2.2). Lines left-aligned at x = −5.0 (font 24), y = 1.3, 0.3, −0.7, −1.6. Icons at x = 4.0.

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "So, today:" | Desk and crux strip `FadeOut`. Hosts → neutral. Header writes (stays → hand-off). |
| 2 | "The stack is automatic: the compiler allocates when you call, and frees when you return. The heap is explicit: you `malloc()` and you `free()`." | "1. Stack: automatic. Heap: malloc / free" + mini stack/heap rows icon. |
| 3 | "Use `sizeof()`, and remember it measures the type, not what the pointer points to. Strings need `strlen() + 1`." | "2. sizeof measures the type; strlen + 1" + "+1" cell icon. |
| 4 | "Seven classic errors: forgetting to allocate, too little, uninitialized, leaks, dangling pointers, double frees, invalid frees." | "3. Seven classic errors" + seven tiny red dots. |
| 5 | "`malloc()` and `free()` are library calls, built on `brk` and `mmap()`. Tools like valgrind help you find the rest." | "4. Library calls on brk / mmap; use valgrind" + magnifier. Hold 1.5 s. |

**Element ledger:**
| Element | In | Out | Exit |
|---|---|---|---|
| Desk, crux strip | S02 | #1 | `FadeOut` |
| Header, 4 lines, 4 icons | #1–#5 | stays → hand-off (out S18 #1) | — |

**Characters:** both neutral.
**Bridge:** the last call is shown; "So, today:" sums up.
**Ends with:** badge; hosts in corner mode (both neutral); recap header, four lines, four icons.

### S18 — Teaser: is that address real?   (beats: B17) · ~0:35
**Purpose:** hook into 15: printed pointers are virtual; how does hardware translate them?
**Starts with:** badge; hosts in corner mode (both neutral); recap header, four lines, four icons.
**Layout:** dialogue mode. Mini terminal (4.4 × 0.8) at (0, 1.9) printing `x = 0x1096008c0`. Below it, a small
`IllusionSplit(at=0, top_y=1.35, bottom_y=−0.3, left_x=−4.0, right_x=4.0)` without titles: left, AS16 (scale 0.35) at (−1.6, 0.5)
with an arrow from the terminal line to its heap; right, PHYS512 (scale 0.35) at (1.6, 0.5) with a "?" arrow from the AS16's heap.

| # | Narration | On screen / animation |
|---|---|---|
| 1 | "One more thing. When I print the pointer `x` from `malloc()`, I get an address. A real address in memory?" | Recap `FadeOut`. Hosts glide to dialogue mode. Student → curious. Mini terminal `FadeIn` and prints the line (out: #4). |
| 2 | "Great question. Remember `va.c` from episode 13, the program that printed the addresses of its code, heap and stack? Every address your program prints is a *virtual* address." | Professor → thinking. The small split, AS16 and the arrow terminal → heap `FadeIn` (out: #4). |
| 3 | "The program thinks the heap lives right there. The hardware knows better." | PHYS512 `FadeIn` at the right with a dashed "?" arrow from AS16's heap to it (out: #4). |
| 4 | "Next time: how does the hardware turn a virtual address into a real one? Address translation." | Professor → happy. Everything (terminal, split, columns, arrows, hosts, badge) `FadeOut`. End card: `VIRT` dot + "Next: 15 · Address Translation" (stays, episode end). Hold 2 s. |

**Element ledger:**
| Element | In | Out | Exit |
|---|---|---|---|
| Recap | S17 | #1 | `FadeOut` |
| Mini terminal | #1 | #4 | `FadeOut` |
| Split, AS16, arrow | #2 | #4 | `FadeOut` |
| PHYS512 + "?" arrow | #3 | #4 | `FadeOut` |
| Hosts, badge | S01 | #4 | `FadeOut` |
| End card | #4 | stays (episode end) | — |

**Characters:** Student curious; Professor thinking → happy.
**Bridge:** the recap's "valgrind help you find the rest" → the Student's "One more thing."
**Ends with:** end card alone (15 opens with a cut and B01's "every printed address is virtual").

## New assets needed
- **`ostep_lib/props/p14_heap.py`** (shared, owner 14; likely reused by 17, free space):
  - `HeapRow(n=12, cell=0.42, label="heap", label_side=UP)`: a row of `n` square cells, hatched (free) by default, with a
    small label; `.cell(i)`, `.cell_center(i)`, `.boundary_x(i)` (x of the left edge of cell i).
  - `heap_block(row, start, k, color, texts=None)` → `HeapBlock` (filled squares over cells `start…start+k−1`;
    `.cells`, `.texts`, `.set_text(i, s)` animation, `.left_tag(text)`).
  - `free_block(block)` → animation: the block fades back into the hatched free cells.
  - `pointer_arrow(src, dst, color, dashed=False)` → an arrow from a stack box (top) to a block cell (bottom), slightly curved.
  - `var_box(name, color)` → the stack-row variable box (one cell, name in mono).
  - `ErrorChip(n, name)` with `.swap_to(n, name)` → `Transform` animation.
  - `BreakMarker(row, i)` with `.move_to_boundary(i)` animation.
  - `GarbageCollector` (broom glyph) with `.sweep(row, blocks)` → animation (moves along the row; frees the given blocks).
- Reused: AS16 (`p13_addrspace.py`), PHYS512 (S18), `UserKernelBoundary`, `KernelToken`, `Computer`, `Padlock`,
  `magnifier_icon`, `Terminal`, `CodeWalker`, `IllusionSplit`.

## Open questions
- **Desk layout:** the heap and stack are shown as horizontal zoom rows pulled out of the 13 address-space map, so
  blocks of 1–10 cells fit and the arrows (stack → heap) run in the free band between them. OK?
- **Error chip** numbering 1–7 is my device (the book lists seven headings without numbers).
- **Book Tip / Aside cards** (S05, S08, S11) are not shown as cards because they have no narration or would cover the desk; their content is spoken.
- **Duration** ~13:30; trim candidates S14, S16, the outcome tags in S09.
