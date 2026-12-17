# Changelog

## Unreleased

- 7 palettes by diagram type in `libraries/by-diagram/`: Interconnection, Action flow, Requirements, Use case, State
  machine, Sequence, General. Each holds the shapes that diagram needs, in the order you reach for them, and its
  starter template. They are the same shapes as the palettes by kind (copied by the generator, not redrawn); 185 of
  the 196 shapes are in at least one.
- The README lists the palettes by diagram type first, with one-click links for them alone and for both arrangements
  (the diagram types on top), and a preview of each.
- The palettes by kind, the single palette and their paths are unchanged.

## 1.0.0 · 2026-12-16

First release.

- 196 shapes in 7 palettes (Structure, Behaviour, Requirements, Relationships, Occurrences, Views, Templates), and the
  same shapes as one palette.
- Ports and parameters on every border, for in, out and inout; reference ports dotted; conjugated and large ports.
- 8 connected starter diagrams (palette 7).
- Every shape carries `kind`, `metaclass` and `library` as shape data.
- Example: a Mars rover on three pages (structure, behaviour, requirements and use cases).
- `docs/coverage.md` and `docs/traceability.csv`: every shape traced to its OMG pictures, sub-clause and grammar
  production of SysML 2.0, clause 8.2.3 (SysML-v2-Release, commit `9546486`).
- Whitepaper: the shapes, their sources, the method, every check and the fidelity of each shape.
