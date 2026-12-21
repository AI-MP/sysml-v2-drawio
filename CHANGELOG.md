# Changelog

## 1.0.0 · 2026-12-21

First release.

- 196 shapes in 7 palettes by kind (Structure, Behaviour, Requirements, Relationships, Occurrences, Views, Templates),
  and the same shapes as one palette.
- The same shapes in 7 palettes by diagram type in `libraries/by-diagram/` (Interconnection, Action flow,
  Requirements, Use case, State machine, Sequence, General): each holds the shapes that diagram needs and its starter
  template; 185 of the 196 shapes are in at least one. The README lists them first, with one-click links.
- Ports and parameters on every border, for in, out and inout; reference ports dotted; conjugated and large ports.
- 8 connected starter diagrams (palette 7).
- Every shape carries `kind`, `metaclass` and `library` as shape data.
- Example: a Mars rover on three pages (structure, behaviour, requirements and use cases).
- `docs/coverage.md` and `docs/traceability.csv`: every shape traced to its OMG pictures, sub-clause and grammar
  production of SysML 2.0, clause 8.2.3 (SysML-v2-Release, commit `9546486`).
- Whitepaper: the shapes, their sources, the method, every check and the fidelity of each shape.
