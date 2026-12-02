# 16 — Segmentation
> Section: Virtualization · Source: Ostep/Chapters/16-vm-segmentation.pdf · Est. duration: ~13:30 (~1,950 spoken words ≈ 13:00 of narration, plus pauses)

## Logline
Base and bounds puts a whole address space in memory, including the big empty gap between heap and stack. Give each logical piece (code, heap, stack) its own base and bounds, and only the used parts take up physical memory. The price: memory chopped into odd-sized holes.

## Learning goals
- After watching, the viewer can explain **segmentation** as "base and bounds per segment", and why it supports **sparse address spaces**.
- Translate a virtual address by hand with a segment register table: find the segment, compute the offset, check bounds, add the base (including a stack address that grows backward).
- Explain the **explicit** (top bits) and **implicit** ways the hardware picks a segment, and the limits of the top-bits scheme.
- Describe the extra hardware bits: **grows positive** and **protection** bits, and how protection enables **code sharing**.
- Explain what the OS must do (context switch, growing segments with `sbrk`, managing free space) and define **external fragmentation** and **compaction**.

## Concepts covered
| Term | Definition (book's wording or faithful paraphrase) | Beat |
|---|---|---|
| Segmentation | Instead of one base and bounds pair in the MMU, one pair per logical segment of the address space. | B03 |
| Segment | A contiguous portion of the address space of a particular length (code, heap, stack). | B03 |
| Sparse address space | A large address space with large amounts of unused space; only the used parts get physical memory. | B03 |
| Segment registers | The MMU's set of base and bounds (size) pairs, one per segment (Figure 16.3). | B04 |
| Offset | Which byte inside a segment an address refers to; the base is added to the offset, not to the raw virtual address. | B06 |
| Segmentation fault / violation | A memory access to an illegal address on a segmented machine; the name persists on machines without segmentation. | B07 |
| Explicit approach | The top bits of the virtual address select the segment; the rest is the offset (VAX/VMS). | B08 |
| Implicit approach | The hardware decides the segment from how the address was formed (PC → code, stack/base pointer → stack, else heap). | B09 |
| Grows-positive bit | Per-segment bit telling the hardware which way the segment grows; the stack grows negative. | B10 |
| Protection bits | Per-segment read / write / execute permissions, checked on every access. | B11 |
| Code sharing | A read-execute code segment mapped into several address spaces at once. | B11 |
| Coarse- vs fine-grained segmentation | A few large segments vs. many small ones, which needs a segment table in memory (Multics, Burroughs B5000). | B12 |
| External fragmentation | Free physical memory chopped into little holes, so a request can fail even though enough bytes are free in total. | B14 |
| Compaction | Stop processes, copy their segments together, update their segment registers, leaving one big free extent. Expensive. | B14 |
| Free-list management algorithms | best-fit, worst-fit, first-fit, buddy: try to keep large free extents; they minimize, but can't remove, external fragmentation. | B14 |

## Script

### B01 — Four gigabytes of air  `cold open` (~0:45)
**Student** (curious): Last time we ended on that slot. Code and heap at the top, stack at the bottom, and a big empty middle.

**Professor** (explaining): Internal fragmentation. With base and bounds, the whole address space goes into physical memory, gap and all.

**Student** (bored): It's sixteen kilobytes. Who cares about a few kilobytes of air?

**Professor** (worried): Nobody, at sixteen kilobytes. Now imagine a thirty-two-bit address space. Four gigabytes. A typical program uses a few megabytes of it.

**Student** (surprised): And base and bounds would still want all four gigabytes in memory?

**Narrator (V.O.):** All of it, resident, for a program using a sliver. That's wasteful. And if the address space doesn't fit in memory at all, the program can't even run. Base and bounds isn't as flexible as we'd like.

*Visual idea:* Callback: process A's 16KB slot from episode 15 with the hatched middle. It stretches and the label changes from "16 KB" to "4 GB", the used parts shrinking to slivers at the ends while the hatched middle fills the screen height.

### B02 — The Crux  `crux` (~0:30)
> **THE CRUX: HOW TO SUPPORT A LARGE ADDRESS SPACE**
> How do we support a large address space with (potentially) a lot of free space between the stack and the heap?
> Tiny pretend address spaces hide the waste. Imagine a 32-bit address space: 4 GB, while a typical program uses megabytes.

**Narrator (V.O.):** So here's what we need to figure out: How do we support a large address space with, potentially, a lot of free space between the stack and the heap? Tiny pretend address spaces hide the waste. Imagine a 32-bit address space: four gigabytes, while a typical program uses megabytes.

*Visual idea:* Crux card (VIRT accent), read aloud, docks to the strip.

### B03 — One base and bounds per segment  `build-up` (~1:10)
**Student** (curious): Couldn't we just... not store the middle?

**Professor** (happy): That's the whole idea, and it's an old one, from the early nineteen-sixties. It's called **segmentation**.

**Narrator (V.O.):** Here's our address space again: code from zero to two kilobytes, the heap from four to seven, the stack near the top end, from fourteen to sixteen. Three logically different pieces. Each one is a **segment**: just a contiguous portion of the address space, of a particular length.

**Narrator (V.O.):** Segmentation says: instead of one base and bounds pair in the MMU, give each segment its own pair. Now the OS can place each segment anywhere in physical memory, independently.

**Narrator (V.O.):** In a physical memory of sixty-four kilobytes, with the OS in the first sixteen, the code goes to thirty-two kilobytes, the heap right after it at thirty-four, and the stack at twenty-eight. The empty middle? It goes nowhere. Only used memory gets physical space.

**Professor** (proud): So an address space can be huge and mostly empty, a **sparse address space**, and it costs only what it uses.

*Visual idea:* AS16 column on the left (Figure 16.1). Its three segments detach as colored blocks and fly into a 64KB physical column on the right (Figure 16.2) to their own places; the hatched free part dissolves instead of flying. Term unveil: segmentation.

### B04 — The segment register table  `build-up` (~0:35)
**Narrator (V.O.):** So each segment needs its own pair. What does the MMU need? Just what you'd expect: three base and bounds pairs. Code: base thirty-two K, size two K. Heap: base thirty-four K, size three K. Stack: base twenty-eight K, size two K.

**Narrator (V.O.):** The size is exactly the bounds register from last time. It tells the hardware how many bytes of this segment are valid.

*Visual idea:* The episode-15 MMU box grows from one register pair to a three-row table (Figure 16.3): Segment | Base | Size, rows tinted by segment color, each row linked to its block in the physical column.

### B05 — Translating an address in the code  `build-up` (~0:35)
**Narrator (V.O.):** Let's translate. The program fetches an instruction at virtual address one hundred. That's in the code segment, which starts at virtual zero.

**Narrator (V.O.):** So the offset into the segment is just one hundred. Check: one hundred is less than two kilobytes, fine. Add the code base, thirty-two kilobytes: thirty-two thousand eight hundred sixty-eight. That's the physical address the memory sees.

*Visual idea:* AddressChip "100" (process color) leaves the CPU, the Code row lights, "<" check passes (green tick), "+ 32K", the chip turns blue as "32868" and lands in the code block.

### B06 — The heap: why we need an offset  `build-up` (~0:55)
**Student** (excited): Easy. Same thing for the heap. Address 4200 plus the heap base.

**Professor** (thinking): Try it.

**Narrator (V.O.):** 4200 plus thirty-four kilobytes is 39,016. And that's wrong: it's past the end of the heap block, in memory that isn't ours.

**Student** (confused): Why didn't it work?

**Narrator (V.O.):** Because the heap doesn't start at virtual zero. It starts at four kilobytes, 4096. What we need first is the **offset** into the heap: which byte inside the segment the address refers to. 4200 minus 4096 is 104. Now add the base: 104 plus thirty-four kilobytes is 34,920. Right inside the heap.

**Professor** (explaining): The base is added to the offset, never to the raw virtual address. For the code it didn't matter, because the code starts at zero.

*Visual idea:* The chip "4200" goes "+ 34K" → "39016" and lands outside the heap block (red cross). Rewind: "4200 − 4096 = 104" appears, then "104 + 34K = 34920", lands inside the heap block (green).

### B07 — The segmentation fault  `build-up` (~0:40)
**Narrator (V.O.):** So the heap translates. And what if the program refers to virtual address seven kilobytes, just past the end of the heap? The offset is three kilobytes, and the heap is only three kilobytes big. The bounds check fails. The hardware traps into the OS, which will likely terminate the process.

**Student** (surprised): Wait. Segment... violation. Segmentation fault!

**Professor** (happy): Now you know where the name comes from. An access to an illegal address on a segmented machine. And, humorously, the name stuck, even on machines with no segmentation at all.

**Student** (frustrated): Less humorous when it's my code.

*Visual idea:* Chip "7K" bounces off the "<" gate, red bolt to the OS. The episode-14 terminal line `Segmentation fault` slides in as a callback. Aside card: "THE SEGMENTATION FAULT".

### B08 — Which segment? The top bits  `build-up` (~1:10)
**Student** (curious): But how does the hardware know that 4200 is a heap address? It just sees a number.

**Narrator (V.O.):** One common way is the **explicit approach**, used by the VAX/VMS system: chop up the address space using the top few bits of the virtual address. We have three segments, so we need two bits. Our virtual addresses are fourteen bits long, so the top two bits pick the segment, and the bottom twelve are the offset.

**Narrator (V.O.):** Zero-zero means code. Zero-one means heap. One-one, as we'll see, is the stack.

**Narrator (V.O.):** Take 4200 again, in binary: zero-one, then zero-zero-zero-zero, zero-one-one-zero, one-zero-zero-zero. The top two bits, zero-one: the heap. The bottom twelve bits: hex zero-six-eight, which is 104. The same offset we computed by hand, for free, just by splitting the bits.

*Visual idea:* A 14-cell bit strip (bit 13 left … bit 0 right), the first two cells tinted "Segment", the other twelve "Offset". 4200's bits fill in; the two segment bits slide to the table and light the Heap row; the twelve offset bits collapse into "104".

### B09 — The hardware's recipe, and its limits  `build-up` (~1:05)
**Narrator (V.O.):** Written as code, here's what the hardware does on every reference. Mask and shift to get the segment number. Mask to get the offset. If the offset is at least the segment's bounds, raise a protection fault. Otherwise, the physical address is the segment's base plus the offset. The offset makes the bounds check easy too.

**Narrator (V.O.):** The top-bits trick has costs. With two bits and only three segments, one quarter of the address space, the one-zero segment, goes unused. Some systems put code and heap in the same segment and use a single bit.

**Narrator (V.O.):** And each segment is capped: two bits chop sixteen kilobytes into four pieces, so a segment can be at most four kilobytes. A heap that wants to grow beyond that is out of luck.

**Professor** (explaining): There's also an **implicit approach**. The hardware looks at how the address was formed. Came from the program counter? It's an instruction fetch: code. Based off the stack or base pointer: stack. Anything else: heap.

*Visual idea:* The book's 9-line pseudocode in a CodeWalker, the highlight walking the lines while the 4200 example plays in the bit strip. Then the bit strip shows its four quadrants 00/01/10/11, the "10" one greys out "unused", and a heap block pushes against a "max 4 KB" wall.

### B10 — The stack grows backward  `build-up` (~1:15)
**Narrator (V.O.):** So far the stack has just sat there, and it's special: it grows backward, toward lower addresses. In physical memory it starts at twenty-eight kilobytes and grows back down to twenty-six, which corresponds to virtual addresses sixteen down to fourteen kilobytes.

**Narrator (V.O.):** So the hardware needs one more bit per segment: does it **grow positive**? One for code and heap, zero for the stack.

**Narrator (V.O.):** Let's translate virtual address fifteen kilobytes, which should land at twenty-seven. In binary it's one-one, then one-one, followed by zeros. Top bits one-one: the stack. The offset in the bottom twelve bits is three kilobytes.

**Student** (confused): Three kilobytes plus twenty-eight is thirty-one. That's not twenty-seven.

**Narrator (V.O.):** Right, a backward segment needs a negative offset. Subtract the maximum segment size, four kilobytes, from the offset: three minus four is minus one kilobyte. Add that to the base: twenty-eight minus one is twenty-seven kilobytes. And the bounds check: the size of the negative offset, one kilobyte, must be at most the segment's current size, two kilobytes. It is.

**Professor** (thinking): A small simplification: we say the stack "starts" at twenty-eight kilobytes, but the first valid byte is really just below it. That keeps the math to base plus offset.

*Visual idea:* The table gains a "Grows +?" column (1, 1, 0) and the segment numbers 00, 01, 11 (Figure 16.4). The stack block in the physical column gets a downward arrow from 28K to 26K. Chip "15K": bits 11|1100 0000 0000, offset 3K, "3K − 4K = −1K", "28K − 1K = 27K", lands one kilobyte below the stack's top edge.

### B11 — Protection bits and sharing  `build-up` (~0:55)
**Narrator (V.O.):** So segments can grow either way. Once segments existed, designers noticed a bonus. Sometimes it's useful to *share* a segment between address spaces, and code sharing especially is still common today.

**Narrator (V.O.):** For that, the hardware needs a few **protection bits** per segment: can a program read it, write it, execute it? Mark the code segment read-execute, and the same physical code can be mapped into many address spaces at once. Each process still thinks it has its own private memory. The OS is secretly sharing it, but nobody can modify it, so the illusion holds.

**Narrator (V.O.):** The hardware check grows one more step: besides bounds, is this access allowed? Write to a read-only segment, or execute from a non-executable one, and the hardware raises an exception.

**Student** (excited): So ten copies of the same program keep one copy of the code!

*Visual idea:* The table gains a "Protection" column: Read-Execute, Read-Write, Read-Write (Figure 16.5). Two small address spaces (A coral, B mint) both send their code segment arrows to the same code block. B tries to write into the code: padlock closes red, bolt.

### B12 — Coarse or fine  `build-up` (~0:35)
**Narrator (V.O.):** So far we have three big segments: code, heap, stack. That's **coarse-grained** segmentation. Some early systems, like Multics, went **fine-grained**: lots of small segments. That needs a segment table stored in memory. The Burroughs B5000 supported thousands of segments, and expected the compiler to chop code and data into them.

**Narrator (V.O.):** The hope was that with fine-grained segments the OS could learn which ones are in use, and use main memory more effectively.

*Visual idea:* The three big blocks split into many thin slices, the table becomes a long scrolling "segment table" card that slides down into the physical column (it lives in memory).

### B13 — What the OS must do  `build-up` (~1:00)
**Narrator (V.O.):** So that's the hardware. What new work falls on the OS? First, an old friend: the context switch. Each process has its own segment registers, so the OS saves them in the process structure when it stops a process, and restores them before it runs again.

**Narrator (V.O.):** Second, segments can grow. A program calls `malloc`. Usually the heap has room. If not, the allocation library makes a system call to grow the heap, the traditional UNIX `sbrk`. The OS updates the segment's size register, and the library carries on. Or the OS says no: there's no physical memory left, or this process already has too much.

**Student** (curious): `sbrk`! The thing you told me never to call myself.

**Professor** (happy): The very same. Now you see what it really does: it moves a segment's bounds.

*Visual idea:* Two PCB cards (A, B) swap on the CPU; their three-row register tables flicker in and out of the MMU. Then the heap block in physical memory grows downward by 1K as `sbrk` crosses the user/kernel line and the Heap row's size ticks 3K → 4K.

### B14 — External fragmentation  `build-up` (~1:30)
**Narrator (V.O.):** The third job is the hardest: managing free space. Before, every address space was the same size, so memory was a row of identical slots. Now every process has several segments, and each might be a different size.

**Narrator (V.O.):** Run for a while, and physical memory fills with little holes of free space. Here: sixty-four kilobytes, the OS in the first eight, three allocated segments, and twenty-four kilobytes free, in three chunks. A process asks for a twenty-kilobyte segment.

**Student** (frustrated): There are twenty-four free! Give it twenty!

**Narrator (V.O.):** Not contiguous. No single hole is big enough, so the request fails. That's **external fragmentation**: free memory chopped into pieces too small to use. Internal fragmentation wasted space inside an allocation. This wastes space between them.

**Professor** (explaining): One fix is **compaction**. Stop the processes, copy their segments into one contiguous region, update their segment registers. Now there's one big free extent.

**Professor** (worried): But copying is memory-intensive and burns processor time. And, ironically, packed segments have no room to grow.

**Narrator (V.O.):** The other fix is a smarter free-list algorithm: best-fit, worst-fit, first-fit, the buddy algorithm, literally hundreds of them. No matter how smart, external fragmentation still exists. A good algorithm only minimizes it. As the book puts it: if a thousand solutions exist, no great one does.

*Visual idea:* Figure 16.6: left, the non-compacted 64KB column (OS 0–8, holes 8–16, 40–48, 56–64... per the figure); a 20KB block hovers, tries each hole and bounces. Term unveil: external fragmentation. Then the segments slide together (compaction), the free space merges, and the 20KB block drops in. Tip card: "IF 1000 SOLUTIONS EXIST, NO GREAT ONE DOES".

### B15 — The big picture  `big picture` (~0:45)
**Narrator (V.O.):** Step back. Segmentation generalizes base and bounds. It supports sparse address spaces, because the gap between the segments never touches physical memory. It's fast: the arithmetic is easy and well suited to hardware. And it brings a fringe benefit: code sharing.

**Narrator (V.O.):** But two problems remain. First, external fragmentation: variable-sized segments chop free memory into odd-sized pieces. Second, and maybe worse, it still isn't flexible enough. A big heap that's only sparsely used is still one segment, and the whole segment must be in memory.

**Student** (sad): So we fixed the hole between the segments, but not the holes inside them.

**Professor** (thinking): Exactly. If the program doesn't use memory the way the segments expect, segmentation doesn't work very well.

*Visual idea:* Illusion split: left, A's address space with three segments; right, three blocks placed in physical memory, the gap gone. Then two warning badges: a fragmented column, and a heap segment with a sparse pattern of used cells, all of it held in physical memory.

### B16 — Recap  `recap` (~0:30)
**Narrator (V.O.):** So, today:
1. **Segmentation**: one base and bounds per segment, so only the used parts of an address space take physical memory.
2. **Translation**: the top bits pick the segment, the rest is the offset; check the offset against the bounds, add the base. The stack uses a negative offset.
3. **Extra bits**: grows-positive for the stack, protection bits for sharing code.
4. The OS saves segment registers at a context switch, grows segments with `sbrk`, and fights **external fragmentation**.

*Visual idea:* Four-item recap list with icons: three blocks flying apart, the bit strip, a padlock on the code row, a fragmented column.

### B17 — Teaser  `teaser` (~0:25)
**Student** (curious): Those little holes. Best-fit, first-fit, buddy... how do they actually decide where a segment goes?

**Professor** (happy): That's a problem the OS shares with every `malloc` library. Keeping track of free space, splitting it, merging it back.

**Professor** (proud): Next time: **free-space management**.

*Visual idea:* The fragmented column; the holes light up and a dotted free list threads through them. End card: "Next: 17 · Free-Space Management".

## Cut / deferred material
- **Homework (`segmentation.py` questions) and references:** cut.
- **Fine-grained segmentation:** one short beat (B12); no detail on segment table formats.
- **Free-list algorithms (best-fit, worst-fit, first-fit, buddy):** only named; covered in 17 (free-space management).
- **"The only real solution is to never allocate in variable-sized chunks" (from the tip):** kept implicitly for the paging episodes (18+); the teaser points to 17 instead, the next chapter.
- **Intel segmentation manuals joke [I09]:** cut.
- **Code-and-heap-in-one-segment detail:** one sentence (B09).

## Callbacks & setups
- Callbacks to earlier episodes:
  - **15 (base and bounds):** internal fragmentation (B01), the MMU box and address chips (B04–B07), the bounds check (B05, B07), the context switch save/restore (B13), the free list (B14).
  - **14 (memory API):** the "Segmentation fault" terminal (B07), `sbrk` and "never call it yourself" (B13), `malloc` (B13).
  - **13 (address spaces):** the AS16 column layout (code / heap / free / stack).
  - **06 (LDE):** exceptions, trap to the OS (B07, B11).
- Setups paid off in later episodes:
  - **17 (free-space management):** best-fit/first-fit/buddy, splitting and coalescing (B14, B17).
  - **18 (paging):** "never allocate in variable-sized chunks"; sparse heaps (B15).

## Open questions
- **Stack virtual range:** the book's Figure 16.1 draws the stack at 14–16KB while the 14-bit split puts segment 11 at 12–16KB with a 4KB max. I narrate "fourteen to sixteen" (its current 2KB size) and only say "max four kilobytes" for the negative offset, matching the book.
- **Figure 16.6 holes:** the book's figure is a bit ambiguous; I'll use the text's numbers (24KB free in three non-contiguous chunks, 20KB request). Scene file will fix exact chunk positions (e.g. 8KB + 8KB + 8KB holes).
- **Length:** ~13:30, inside the 8–15 range. B14 is the heaviest beat; B12 could be cut if needed.
- **Teaser target:** the book's summary points toward paging ("never allocate variable-sized chunks"), but the next chapter is free-space management, so the teaser hooks 17.
