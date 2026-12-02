# Shared assets for episodes 12–15 (memory virtualization)

Same rules as `_shared-assets-05-11.md`: build each asset **once**, under the canonical name, in
its owner's `ostep_lib/props/pNN_*.py`. Later episodes import it.

## New props (one owner each) — all built

| Canonical | Owner (file) | Used by | Spec / status |
|---|---|---|---|
| **`address_space_16kb()`** ("AS16") → `AddressSpace` | 13 (`p13_addrspace.py`) | 12 (no addresses, `translucent=True`), 13, 14 (the desk map), 15 | Built during 12. Regions code / heap / (free, 6) / stack; addresses 0KB, 1KB, 2KB, 15KB + 16KB under the column; hatched free with a not-to-scale break mark; owner frame. `.grow_heap(k)`, `.grow_stack(k)`, `.region_arrows()`, `.set_owner(color)`; parts `code/heap/free/stack`, `hatch`, `brk`, `free_plate`, `frame`, `end_address`. |
| **`physical_512kb()`** → `PhysicalMemory`, **`memory_copy_fly()`** | 13 (`p13_addrspace.py`) | 13, 14 (teaser), 15 (`memory_copy_fly` in S06) | Figure 13.2: OS / free / C / B / free / A / (free, 2), 0KB…512KB. `.slice_of(name)`, `.address(label)`, `.fill_slice(name)`, `.show_free()`, `filled=False` for reveals. `memory_copy_fly(source, rect)` → `(copy, anim)`. |
| Heap helpers: `HeapRow`, `heap_block`/`HeapBlock`, `free_block`, `pointer_arrow`, `var_box`, `ErrorChip`, `BreakMarker`, `GarbageCollector`, `NUL` | 14 (`p14_heap.py`) | 14, likely 17 (free space) | The "memory desk": zoom rows of byte-cells pulled out of AS16 (heap row on top, stack row below). See `14-vm-api.md`, "New assets needed". |
| **`MMU`**, **`AddressChip`**, **`TranslationStage`**, `physical_64kb()` → `PhysMem64`, `translation_formula()` | 15 (`p15_mmu.py`) | 15, later VM episodes (16+) | Bounds/base cells, comparator "<", adder "+"; `translate(chip, start, end, new_text, ok)`. `physical_64kb` is Figure 15.2 (four 16KB slots). See `15-vm-mechanism.md`. |

Already existing and reused: `EyeIcon` (p10), `Padlock` (p07), `KernelToken`, `TrapTable`,
`ProtocolChart` (p06), `RegisterBank`, `PCBCard`, `RoboticArm` (p04), `CodeWalker` (p05), `Terminal`,
`UserKernelBoundary`, `MappingArrows` (ov), `IllusionSplit` (titles at y = 2.25).

## Continuity decisions
- **Colors:** A coral, B mint, C gold (as in 05–11).
- **Unveiled terms:**
  - 12 has none (notes only: virtual address, physical address, address space, isolation).
  - 13: *address space*, *virtual address*, *virtualizing memory* (stack and heap are notes).
  - 14: *heap*, *malloc()*, *buffer overflow*, *memory leak*.
  - 15: *address translation*, *dynamic relocation*, *MMU*, *internal fragmentation*.
- **Handoffs:**
  - 11 → 12: 11's end card "Next: 12 · …"; 12 opens with the Student's "So, are we done with virtualization?".
  - 12 → 13: 12's teaser shows the translucent AS16 under a "?"; end card "Next: 13 · Address Spaces"; 13's B01 calls back to "every address is virtual".
  - 13 → 14: 13's teaser is the Student's `malloc(?)` bubble over AS16; end card "Next: 14 · Interlude: Memory API".
  - 14 → 15: 14's S18 calls back to `va.c` (prints `x = 0x1096008c0`, the heap address from 13); 15's B01 picks up "every printed address is virtual".
  - 15 → 16: the teaser slices AS16 into code / heap / stack with their own base/bounds; end card "Next: 16 · Segmentation".
- **Crux strips** are swapped for the canonical `crux_card().strip()` right after docking (a docked card renders a hair differently from `strip()`), so the next scene's start matches exactly.
