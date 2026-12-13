# Information !i Gravitation

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25024140.svg)](https://doi.org/10.5281/zenodo.25024140)

> *«Вселенная не играет в кости. Не её масштаб.»*  
> *Посвящается памяти моего деда, — механика с абсолютным слухом, который был моим педантичным романтиком, архивом смысла.*

**[Launch Interactive M504 Möbius Cell Explorer (GitHub Pages)](https://ma555ter.github.io/Information-i-Gravitation/)**

**Unified Relational & Graph Database Architecture bridging Discrete Information (`GAUDI ISA` / `cell !i`) and Continuous Gravitation / Thermodynamics (`504 : 168 : 24 : 21`).**

Integrates the computational, mechanical, and thermodynamic contours from:
* [**Da-Vinchi-Gaudi**](https://github.com/ma555ter/Da-Vinchi-Gaudi) (`DOI: 10.5281/zenodo.24723558`) — x86-64 GAUDI processor, Fano/Octonion $\mathbb{Z}_7$ algebra, and $504:168:24$ spherical gear drive.
* [**Gaudi-Vortex-Thermodynamics**](https://github.com/ma555ter/Gaudi-Vortex-Thermodynamics) — Ranque-Hilsch $21:24$ thermal separation and Onsager $T < 0$ ($G_{168}$) vortex lattices.

## Architecture Overview

1. **Atomic Database Quantum (`core/mobius_cell.asm`):**
   * Branchless System V AMD64 x86-64 implementation of a **32-byte Möbius strip cell** (`arity=2`, `mod 4`).
   * Pairs of cells ($32 \times 2 = 64\text{ bytes}$) align directly to a single CPU L1 cache line (`gaudi_state`).
   * Uses `phase_parity` (`ecx = phase & 1`) to select transitions (`next_unpack` vs. `next_archive`) and flip `entropy_arrow` (`xor [rdi+12], ecx`) without conditional branches.
2. **Unified SQLite & Binary Manifold (`db/build_unified_db.py`):**
   * Generates `db/information_gravitation.db` (`mobius_cells`, `m504_state_manifold`, `fano_octonion_triads`, `invariants_core`, `duality_bridges`) alongside `db/mobius_cells_504.bin` ($504 \times 32 = 16,128\text{ bytes}$).

## Quick Start

```bash
python3 db/build_unified_db.py
nasm -f elf64 core/mobius_cell.asm -o core/mobius_cell.o
gcc -O2 -std=c11 core/run_mobius_bench.c core/mobius_cell.o -o core/run_mobius_bench
./core/run_mobius_bench
```

*Author: Sergey Loginov (ORCID: 0009-0004-1837-2053) • MIT License*

---
**[Launch Interactive M504 Web Explorer](https://ma555ter.github.io/Information-i-Gravitation/)**

- [**Homo-Sapiens**](https://://github.comma555ter/Homo-Sapiens) — **Bio-Cognitive & Chronobiological Observer Contour (`!i`)** (504h = 21d×24h cycle, 72 bpm Ω-resets & 24-vertebrae catenary arch)
- [**Quantum-Field**](https://://github.comma555ter/Quantum-Field) — **Octonionic Fano Lattice QFT & Spin(8) Triality** (21 bosonic generators, 24 fermionic spinors & 72 Ω-renormalization resets)
- [**Info-Field**](https://://github.comma555ter/Info-Field) — **Topological Information Field Theory (`Memory !i Rapidity`)** (Fano-Hamming `[7,4,3]` self-correction & reversible Landauer-Carlstrom transport)
