# 17 — Free-Space Management
> Section: Virtualization · Source: Ostep/Chapters/17-vm-freespace.pdf · Est. duration: ~14:00 (~2,050 spoken words ≈ 13:40 of narration, plus pauses)

## Logline
Twenty bytes are free, and a request for fifteen fails. This episode opens up the allocator, the code behind `malloc()` and `free()` (and behind the OS handing out segments): how it splits and merges free chunks, how it finds a chunk's size from just a pointer, how it builds its list *inside* the free space, and which chunk it should pick, from best fit to the buddy allocator.

## Learning goals
- After watching, the viewer can explain **external fragmentation** with the book's 30-byte example, and why it makes requests fail even when enough total memory is free.
- Trace a **free list** through **splitting** (on `malloc`) and **coalescing** (on `free`), and explain why coalescing matters.
- Explain the **header** in front of every allocated chunk (size + magic number) and how `free(ptr)` finds it with pointer arithmetic; explain how the free list is **embedded** in the free space itself.
- Compare **best fit, worst fit, first fit and next fit** on the book's 10/30/20 example, and name their costs.
- Describe **segregated lists / the slab allocator** and the **binary buddy allocator**, and the trade-off each makes.

## Concepts covered
| Term | Definition (book's wording or faithful paraphrase) | Beat |
|---|---|---|
| Free-space management | Keeping track of which parts of a region are free, so variable-sized requests can be satisfied. | B01, B02 |
| External fragmentation (callback) | Free space chopped into little pieces of different sizes; a request can fail even though the total free space exceeds it. | B01 |
| `malloc(size)` / `free(ptr)` interface | `malloc` takes a size and returns a pointer to a region at least that big; `free` takes only the pointer, not the size. | B03 |
| Heap | The region a memory-allocation library manages. | B03 |
| Free list | The data structure (not necessarily a list) that references all free chunks of the managed region. | B03, B04 |
| Internal fragmentation (callback) | Space handed out but unasked for: waste *inside* an allocated chunk. | B03, B15 |
| Compaction | Moving allocated chunks to merge free space; impossible here, because the program holds pointers to them. | B03 |
| Splitting | Cutting a free chunk in two: one part goes to the caller, the rest stays on the list. | B05 |
| Coalescing | When a chunk is freed, merging it with neighbouring free chunks into one larger free chunk. | B06 |
| Header | A small block kept just before each allocated chunk, holding at least its size (here also a magic number). | B07 |
| Magic number | A known value in the header, checked on `free` as an integrity test. | B07 |
| Embedded free list | The free list's nodes (size, next) stored inside the free chunks themselves. | B08 |
| `sbrk` (growing the heap) | System call an allocator can use to ask the OS for more heap; the OS maps more physical pages into the address space. | B11 |
| Best fit | Search the whole list; return the smallest chunk that is big enough. | B12 |
| Worst fit | Search the whole list; return the largest chunk, keep the (large) remainder. | B12 |
| First fit | Return the first chunk that is big enough. | B13 |
| Address-based ordering | Keeping the free list sorted by address, which makes coalescing easier. | B13 |
| Next fit | First fit, but start each search where the last one stopped. | B13 |
| Segregated lists | A separate list for one popular request size; other requests go to a general allocator. | B14 |
| Slab allocator / object caches / slabs | Bonwick's kernel allocator: per-object-type caches that get slabs from the general allocator and keep free objects pre-initialized. | B14 |
| Binary buddy allocator | Free memory as one 2^N block, split in halves until a block just fits; on free, merge with the buddy, recursively. | B15 |
| Scaling | Searching lists is slow; advanced allocators use trees and multiprocessor-aware designs. | B16 |

## Script

### B01 — Twenty bytes free, and still no  `cold open` (~0:45)
**Student** (frustrated): I asked for fifteen bytes. Fifteen! And `malloc` said no.

**Professor** (thinking): How much memory was free?

**Student** (frustrated): Twenty bytes. I counted.

**Professor** (explaining): Let's look at your heap. Thirty bytes in total. The first ten are free. The middle ten are in use. The last ten are free. Twenty free bytes, yes. But where would you put fifteen of them in a row?

**Student** (surprised): Oh. Nowhere. Each hole is only ten.

**Narrator (V.O.):** That's the problem we met last episode, when segmentation left physical memory full of holes: **external fragmentation**. The free space gets chopped into little pieces of different sizes, and a request fails even though the total free space is bigger than the request. Today we open up the code that has to fight it.

*Visual idea:* The book's 30-byte strip (free 0–10, used 10–20, free 20–30) built from the episode-14 heap blocks. A 15-byte block (process color) hovers above and tries each hole; it overhangs both and bounces. A "20 free" counter next to the strip turns red.

### B02 — The Crux  `crux` (~0:45)
> **THE CRUX: HOW TO MANAGE FREE SPACE**
> How should free space be managed, when satisfying variable-sized requests?
> What strategies can be used to minimize fragmentation? What are the time and space overheads of alternate approaches?

**Narrator (V.O.):** If every request were the same size, this would be easy. Chop memory into equal pieces, keep a list of the free ones, and hand out the first. We'll do exactly that soon, and it has a name: paging. The hard and interesting case is when requests come in every size.

**Narrator (V.O.):** And that happens in two places we already know: inside a `malloc` library, which manages a process's heap, and inside an OS that uses segmentation to place segments in physical memory. So here's what we need to figure out: How should free space be managed, when satisfying variable-sized requests? What strategies can be used to minimize fragmentation? What are the time and space overheads of alternate approaches?

*Visual idea:* Left, a row of identical boxes with a short "free" list (easy). Right, a row of odd-sized blocks (hard), with two small labels under it: "malloc library (heap)" and "OS (segments)". Then the crux card (VIRT accent) writes and docks.

### B03 — The ground rules  `build-up` (~1:15)
**Narrator (V.O.):** Before we build anything, let's fix the rules of the game. We'll play the role of a user-level `malloc` library.

**Narrator (V.O.):** The interface is the one from episode fourteen. `malloc` takes a size, the number of bytes the program wants, and returns a pointer to a region at least that big. `free` takes the pointer, and nothing else. Notice that: the program never tells the library how big the chunk was. The library has to figure that out by itself.

**Narrator (V.O.):** The region the library manages is the **heap**. And to remember which parts of it are free, it keeps a data structure called the **free list**. It doesn't have to be a list, really. Any structure that tracks the free chunks will do.

**Student** (curious): You said fragmentation. The one inside the slot, from episode fifteen?

**Professor** (explaining): That's the other kind. If the library hands out more than was asked for, the extra is wasted *inside* the chunk: internal fragmentation. It happens, but today we mostly care about the external kind, the holes *between* chunks.

**Narrator (V.O.):** Two more rules. Once a chunk is handed out, it can't move. The program holds a pointer to it, so the library can't slide chunks together to close the holes. That trick, **compaction**, is off the table. And the heap is one region of fixed size. Real libraries can ask the OS for more, and we'll see how later.

*Visual idea:* A small code card with `void *malloc(size_t size)` and `void free(void *ptr)`; `ptr` lights and the absent size gets a "?". The heap strip returns with a free-list card beside it. Two padlocks for the rules: "no moving" (a pointer arrow pinned into a used block) and "fixed size" (the strip's end wall).

### B04 — The free list  `build-up` (~0:40)
**Narrator (V.O.):** So, back to the thirty-byte heap. What does its free list look like?

**Narrator (V.O.):** Two entries. One says: a free chunk at address zero, ten bytes long. The other: a free chunk at address twenty, also ten bytes long. A head pointer to the first, and the last one points to null.

**Narrator (V.O.):** A request for more than ten bytes fails: it returns null. A request for exactly ten is easy: either chunk will do. But what about a request for *less* than ten?

*Visual idea:* Under the strip, the book's list: `head → [addr 0, len 10] → [addr 20, len 10] → NULL`, round nodes with arrows. Each node is tied to its hole in the strip by a thin dashed line.

### B05 — Splitting  `build-up` (~0:40)
**Narrator (V.O.):** Say the program asks for a single byte. The allocator finds a free chunk that can satisfy the request, and cuts it in two. The first piece goes to the caller. The second stays on the list. That's called **splitting**.

**Narrator (V.O.):** If it picks the second chunk, `malloc` returns twenty, the address of the one-byte region. And the list barely changes: the free chunk now starts at twenty-one, and it is nine bytes long.

**Narrator (V.O.):** For now we're pretending there's no bookkeeping in the heap at all. That's unrealistic, and we'll fix it in a minute.

*Visual idea:* The 20–30 hole splits: a thin one-byte slice turns "used" (process color) and a pointer arrow `ptr = 20` points at it. The second node's labels tick: `addr 20 → 21`, `len 10 → 9`.

### B06 — Coalescing  `build-up` (~1:00)
**Narrator (V.O.):** Splitting cuts chunks up. So something must glue them back together. Back to the original heap: free ten, used ten, free ten.

**Narrator (V.O.):** Now the program frees the middle chunk. If the library simply adds it to the list, we get three entries: ten bytes at ten, ten bytes at zero, ten bytes at twenty.

**Student** (confused): But the whole heap is free now. All thirty bytes.

**Professor** (worried): And yet a request for twenty fails. The list says: three chunks of ten. A simple scan never sees anything bigger.

**Narrator (V.O.):** The fix: when a chunk is freed, look at the addresses of the chunk you're returning and of the nearby free chunks. If the new chunk sits right next to one, or two, existing free chunks, merge them into one larger free chunk. That's **coalescing**. After it, the list has one entry: thirty bytes at address zero. Exactly the heap we started with, before any allocation.

*Visual idea:* The middle block fades to free; the list grows to three nodes, out of order. A 20-byte request hovers and bounces. Then the three holes slide their walls away and fuse into one 30-byte free block; the three nodes merge into `[addr 0, len 30]`. Term unveil: coalescing.

### B07 — How big was that chunk?  `build-up` (~1:10)
**Narrator (V.O.):** Now the bookkeeping we skipped. Remember, `free` gets only a pointer. So how does the library know how much to put back on the list?

**Narrator (V.O.):** Most allocators store a little extra information in a **header**, kept in memory just before the chunk they hand out. The program calls `malloc` of twenty, and gets back `ptr`. Right above `ptr` sits the header. It holds at least the size, twenty. Ours also holds a **magic number**, a fixed value like one-two-three-four-five-six-seven, for a quick integrity check.

**Narrator (V.O.):** When the program calls `free` of `ptr`, the library does simple pointer arithmetic: step back by the size of one header, and you are on the header. It checks that the magic number is right. And it reads the size.

**Student** (curious): So a freed chunk is twenty bytes?

**Professor** (explaining): Twenty plus the header. That small detail matters. When the program asks for N bytes, the library doesn't look for a free chunk of N. It looks for N plus the size of the header.

*Visual idea:* The book's Figure 17.1 then 17.2: a tall block, a grey header slab on top (`size: 20`, `magic: 1234567`), `ptr` arrow pointing just below it, `hptr` above. Code card: `header_t *hptr = (header_t *) ptr - 1;` and the `hptr` arrow slides up by one header. A brace "N + header" spans the whole thing.

### B08 — A list inside the free space  `build-up` (~1:00)
**Narrator (V.O.):** One more puzzle. So far the free list has been a picture. Where does it actually live?

**Student** (curious): Easy. Every time you need a new node, call `malloc`.

**Professor** (happy): From inside `malloc`?

**Student** (sad): …Oh.

**Narrator (V.O.):** Right. The library can't call itself. Instead, it builds the list *inside the free space itself*. Sounds weird. It isn't that weird.

**Narrator (V.O.):** Say the heap is four kilobytes, 4096 bytes, obtained from the OS with `mmap`. Each node of the list is just two fields: a size, and a pointer to the next node. At the start, there is one node, sitting at the very beginning of the heap. Its next is null. And its size is 4096 minus the size of the node itself: 4088 bytes. Say this heap starts at virtual address sixteen kilobytes.

*Visual idea:* Code card with `typedef struct __node_t { int size; struct __node_t *next; } node_t;`. Then Figure 17.3: a tall heap column at "16KB", a header slab `size: 4088 / next: 0` at the top, `head` arrow, the rest marked "free".

### B09 — Three allocations  `build-up` (~0:55)
**Narrator (V.O.):** Now the program asks for a hundred bytes. There's only one free chunk, so it's chosen, and split. The first part gets an eight-byte header plus the hundred bytes, so one hundred and eight bytes in all. The library returns a pointer just past the header. The rest stays free, and the single node shrinks: 4088 minus 108, that's 3980.

**Narrator (V.O.):** Two more requests of a hundred bytes each. Now the first three hundred and twenty-four bytes of the heap are allocated: three headers, three hundred-byte regions. The free list is still dull: one node, pointed to by `head`, now 3764 bytes.

*Visual idea:* Figure 17.4: a block (`size: 100 / magic`) grows down from the top of the column; `head` slides down to the free node, whose `size` ticks 4088 → 3980. Then two more blocks stack under it (Figure 17.5), `size` ticks to 3764.

### B10 — Freeing, and the mess  `build-up` (~1:15)
**Narrator (V.O.):** Now the program returns the middle chunk: `free` of 16500. That's the start of the heap, 16384, plus the first chunk's 108 bytes, plus this chunk's own eight-byte header.

**Narrator (V.O.):** The library reads the header, sees a hundred bytes, and inserts the chunk at the head of the free list. Its next points to the big chunk. Our list finally has two entries. And yes, the free space is fragmented. Unfortunate, but common.

**Narrator (V.O.):** Now the last two chunks are freed as well. Without coalescing, here's the result: four free chunks, a hundred, a hundred, a hundred, and the big one, linked in a scrambled order.

**Student** (surprised): Everything's free, and it looks like a mess.

**Professor** (explaining): Because we forgot to coalesce. Go through the list, merge the neighbours, and the heap is whole again.

*Visual idea:* Figure 17.6: the middle block's `magic` field becomes `next: 16708` and a long arrow loops to the big node; `head` moves up to it. Then Figure 17.7: the other two blocks turn free too, with tangled `next` arrows crossing back and forth. Finally all four slabs merge into one long free chunk with a single `head` arrow.

### B11 — Running out  `build-up` (~0:35)
**Narrator (V.O.):** One last mechanism. What should the library do when the heap runs out of space?

**Narrator (V.O.):** The simplest answer is to fail, and return null. In some cases that's the only option. And it's an honorable approach. You tried, and though you failed, you fought the good fight.

**Narrator (V.O.):** Most allocators start with a small heap, and ask the OS for more when they run out. On most UNIX systems that's a system call like `sbrk`. The OS finds free physical pages, maps them into the address space of the process, and returns the new end of the heap. Now the request can be served.

*Visual idea:* A request bounces off a full heap; a small "NULL" with a tiny medal. Then an `sbrk` arrow crosses the user/kernel line to the OS, and the heap column grows downward.

### B12 — Best fit and worst fit  `build-up` (~1:10)
**Narrator (V.O.):** That's the machinery. Now the decisions: when several free chunks could serve a request, *which one* should we pick? That's policy.

**Narrator (V.O.):** The ideal allocator is fast and minimizes fragmentation. But the stream of `malloc` and `free` calls is decided by the program, and it can be anything. Any strategy can do badly given the wrong inputs. So there's no "best" approach, only trade-offs.

**Narrator (V.O.):** Take a free list with three chunks: ten, thirty, and twenty. Headers ignored. A request comes for fifteen.

**Narrator (V.O.):** **Best fit**: search the entire list, and among the chunks big enough, return the smallest. Here, twenty. The list becomes ten, thirty, five. The idea is to waste as little as possible. But notice that leftover five: best fit tends to leave tiny chunks behind. And a naive search through the whole list is slow.

**Narrator (V.O.):** **Worst fit** is the opposite: find the *largest* chunk, return fifteen bytes of it, keep the rest. Here, thirty. The list becomes ten, fifteen, twenty. The hope is to leave big chunks free instead of lots of small ones. But it also searches the whole list, and most studies show it does badly: more fragmentation, still high overheads.

*Visual idea:* The book's list `head → 10 → 30 → 20 → NULL`. A spotlight (policy icon) scans every node for best fit and lands on 20, which splits to 5 (a tiny sliver highlighted). Reset; worst fit lands on 30 → 15. A small "search: whole list" tag under each.

### B13 — First fit and next fit  `build-up` (~0:55)
**Student** (bored): Both of them read the entire list. Every time?

**Professor** (happy): Then don't. **First fit**: walk the list and take the first chunk that's big enough.

**Narrator (V.O.):** In our example, first fit also picks thirty, the same result as worst fit. The difference is the search: first fit stops as soon as it finds one. That's speed. The downside: the beginning of the list slowly fills with small leftover pieces.

**Narrator (V.O.):** So the order of the list matters. One approach is **address-based ordering**: keep the list sorted by address. Then neighbours in memory are neighbours in the list, coalescing becomes easier, and fragmentation tends to drop.

**Narrator (V.O.):** **Next fit** is a small twist. Instead of starting every search at the beginning, keep a pointer to where you stopped last time, and continue from there. The searches spread through the whole list, and the front doesn't get splintered. Performance is about the same as first fit.

*Visual idea:* Same list. First fit: the spotlight stops at 30 after two nodes; 20 is never visited (dim). Then the list re-sorts by address. Next fit: a small bookmark arrow stays on the list after a search and the next one starts there.

### B14 — A list per size  `build-up` (~1:05)
**Narrator (V.O.):** Beyond these basics, people have tried many other ideas. Here are two.

**Narrator (V.O.):** First: **segregated lists**. If a program makes one or two popular-sized requests over and over, keep a separate list just for objects of that size. Everything else goes to a general allocator. Fragmentation is much less of a concern, and requests of the right size are fast: no search at all.

**Student** (curious): But how much memory do you give each list?

**Professor** (proud): The right question. One famous answer is the **slab allocator**, by Jeff Bonwick, for the Solaris kernel.

**Narrator (V.O.):** When the kernel boots, it creates a few **object caches**, one per kind of kernel object that gets requested often: locks, file-system inodes, and so on. Each one is a segregated free list. When a cache runs low, it asks the general allocator for some **slabs** of memory. When all the objects in a slab are free, the general allocator can take it back, for example when the VM system needs memory. And one more trick: freed objects stay *initialized*, so the kernel skips the costly setup next time.

*Visual idea:* Three small bins labelled by size feed from one big general-pool box. Then the slab version: "lock" and "inode" caches, a slab (a strip of identical cells) travels from the general pool to a cache, and later returns empty.

### B15 — The buddy allocator  `build-up` (~1:15)
**Narrator (V.O.):** The second idea starts from what we saw with the thirty-byte heap: coalescing is critical. So why not design the allocator around making coalescing *simple*? That's the **binary buddy allocator**.

**Narrator (V.O.):** Think of free memory as one big space of size two to the N. Here, sixty-four kilobytes. A request comes for seven kilobytes. The allocator divides free space by two, again and again, until a block is just big enough. Sixty-four becomes two thirty-twos. Thirty-two becomes two sixteens. Sixteen becomes two eights. One more split would be too small. So the leftmost eight-kilobyte block goes to the user.

**Student** (curious): It asked for seven and got eight.

**Professor** (explaining): Internal fragmentation. You can only hand out power-of-two blocks.

**Narrator (V.O.):** The beauty is in `free`. When the eight-kilobyte block comes back, the allocator checks its **buddy**, the other eight. Free? Merge into sixteen. Is that sixteen's buddy free? Merge into thirty-two. And so on, up the tree, until the whole space is restored or a buddy is in use.

**Narrator (V.O.):** And finding a buddy is cheap. The addresses of two buddies differ by a single bit, and which bit depends on the level in the tree.

*Visual idea:* Figure 17.8 as a tree: a 64KB bar splits into 32|32, the left into 16|16, the left into 8|8; the leftmost 8 turns dark (allocated, with a 1KB hatched sliver for internal waste). On free, the pairs fuse back up the tree. Two buddy addresses shown in binary with one differing bit lit.

### B16 — Faster, bigger  `build-up` (~0:25)
**Narrator (V.O.):** A big problem with many of these approaches is **scaling**. Searching a list is slow. So advanced allocators use fancier data structures: balanced binary trees, splay trees, partially-ordered trees. And with many processors running many threads, a lot of work has gone into allocators that scale on multiprocessors. The book points to two: Hoard, and jemalloc. If you're curious about the real world, read how the glibc allocator works.

*Visual idea:* The linked list morphs into a small balanced tree; then four CPU chips each with a small local pool.

### B17 — The big picture  `big picture` (~0:30)
**Narrator (V.O.):** Step back. Every allocator has two halves. The mechanisms: splitting, coalescing, headers, and a free list that lives inside the free space. And the policies: best, worst, first and next fit, segregated lists and slabs, buddies. Each policy trades speed against wasted space, and none is best for every workload. The more you know about the workload, the better you can tune the allocator for it.

*Visual idea:* Two columns: a gears column (mechanism icons, each a small thumbnail from earlier beats) and a spotlight column (policy names). A "workload" dial between them.

### B18 — Recap  `recap` (~0:30)
**Narrator (V.O.):** So, today:
1. **External fragmentation**: enough free bytes in total, but no single chunk big enough.
2. The allocator tracks free chunks in a **free list**, **splits** them to serve requests, and **coalesces** them on free.
3. A **header** before each chunk stores its size, so `free` needs only a pointer. The free list itself lives inside the free space.
4. **Best, worst, first and next fit** trade search time against fragmentation.
5. **Segregated lists, slabs and buddies** make common cases fast, or coalescing easy.

*Visual idea:* Five-item recap list with icons: the 30-byte strip, a split/merge pair, a header slab, a spotlight on a list, a buddy tree.

### B19 — Teaser  `teaser` (~0:25)
**Student** (curious): All this pain comes from chunks of different sizes, right?

**Professor** (happy): Right. So what if every chunk were the same size? Chop memory into small, fixed-size pieces, keep a list of the free ones, and hand out the first.

**Student** (excited): No holes, no fitting, no coalescing!

**Professor** (proud): That's the next episode: **paging**.

*Visual idea:* The odd-sized heap blocks re-snap into a grid of equal tiles; a short list of free tiles appears. End card: "Next: 18 · Introduction to Paging".

## Cut / deferred material
- **Homework (`malloc.py` simulator questions):** cut.
- **Aside "Great engineers are really great"** (Bonwick, the "100x" quote): cut; it doesn't serve the story. Bonwick is named once in B14.
- **References (Wilson survey, Knowlton, Bonwick, Berger/Hoard, Evans/jemalloc, glibc article) and footnotes** (Wilson's 80 pages, garbage-collected languages allowing compaction, Knuth/TeX trivia): cut, except Hoard, jemalloc and glibc named in B16.
- **Compaction by the OS for segmentation:** mentioned only as "off the table" for a malloc library (B03); covered in episode 16.
- **The `mmap()` call arguments** (`PROT_READ|PROT_WRITE`, `MAP_ANON|MAP_PRIVATE`): shown at most as a short code line, not explained.
- **`assert(hptr->magic == 1234567)`:** spoken as "checks the magic number" rather than shown as code.

## Callbacks & setups
- Callbacks to earlier episodes:
  - **14 (memory API):** the `malloc`/`free` interface, the heap, the heap blocks and pointer arrows (B03, B05, B07), `mmap` and `sbrk`/`brk` from "under the hood" (B08, B11).
  - **15 (address translation):** the OS's free list of slots, internal fragmentation in the slot (B03), the 16KB virtual address.
  - **16 (segmentation):** physical memory full of holes, external fragmentation, compaction (B01, B03). Exact wording depends on how 16 ends.
  - **Mechanism vs. policy** icons (gears vs. spotlight) for B12 and B17.
  - **06 (LDE):** the user/kernel line crossed by `sbrk` (B11).
- Setups paid off in later episodes:
  - **Paging (18):** fixed-size units make free-space management easy (B02, B19).
  - **Concurrency section:** multiprocessor allocators and locks (B14 mentions locks as kernel objects; B16).
  - **File systems:** inodes appear as slab objects (B14); the term returns in the Persistence section.

## Open questions
- **External fragmentation as a callback:** I assume episode 16 (segmentation, written in parallel) introduces and unveils *external fragmentation* and *compaction*, as the book's chapter 16 does. Here they are spoken and noted, not unveiled. If 16 didn't unveil them, upgrade *external fragmentation* to an unveil in B01.
- **Unveiled terms (3):** *coalescing* (B06), *header* (B07), *binary buddy allocator* (B15). Everything else is a docked note or spoken only. *Free list* was already named in episode 15.
- **Length:** ~14:00 is inside the range but long-ish. Candidate cuts if needed: B16 (other ideas) and the "next fit" paragraph of B13.
- **B10 numbers:** the book's Figure 17.7 shows the free list order `head → 100 (16384) → 100 (16492)…`; the exact next-pointer values (16492, 16708, 16384) are shown in the figure but not narrated, to keep the beat audible.
