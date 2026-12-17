# Sources

What the SysML v2 Shape Library for draw.io 1.0.0 is drawn from, in which version, and under which rights.

| Source | What we use | Version | Rights |
|---|---|---|---|
| **OMG Systems Modeling Language (SysML) 2.0**, Part 1 Language, clause 8.2.3 Graphical Notation | The normative graphical notation: one grammar production per shape, each with a picture | formal/26-03-02 | © the organisations named in the specification |
| **SysML-v2-Release** repository, `bnf/SysML-graphical-bnf.kgbnf` and `bnf/images/` ([github.com/Systems-Modeling/SysML-v2-Release](https://github.com/Systems-Modeling/SysML-v2-Release)) | The same grammar as a file and its 284 pictures as SVG; used to trace each shape and to compare | commit `9546486f49f704d1df092e3f252f4fcfbce534dd` (28 Oct 2026) | Specification material: as above. Software and models: EPL-2.0 |
| **Intro to the SysML v2 Language – Graphical Notation** (S. Friedenthal) | Examples only. Where it differs from the specification, the specification wins | 2021–2023 | CC BY 4.0 |
| **draw.io** | The target tool: its shapes, line ends and stencil format | 32.7.4 | Apache-2.0 |

## The OMG files we checked against

| File | SHA-256 |
|---|---|
| `bnf/SysML-graphical-bnf.kgbnf` (CRLF line ends, as checked out on Windows) | `273eed9d4ada36f10de7d1fa816e66af5bd8796159797e1d892f8eff06516c97` |
| `bnf/SysML-graphical-bnf.kgbnf` (LF line ends) | `f70506f9f0b89b473cb46cb37115216dfb309940d227ee1b8be1f9cfbbd0983e` |

- The grammar's comments name the sub-clause (`// Clause 8.2.3.x`) and its productions name their pictures
  (`<img src="images/NAME.svg">`). `build/traceability.py` reads both, so every row of `traceability.csv` names a
  picture that exists and the sub-clause and production that refer to it.
- The OMG release 2026-10 of 9 December 2026 (commit `15e8a465123a86a928d0021febdcaddcd8294679`) has no change under
  `bnf/` since the commit above.
- Coverage: 198 OMG pictures are drawn (196 of the 272 the grammar refers to, and
  2 that are in `bnf/images` but not in the grammar). 76 are not drawn, 54 of them
  compartments. 25 sub-clauses: 8.2.3.3 to 8.2.3.27. Coverage counts the pictures the shapes follow; it does not measure
  the conformance of a tool or a model.

## What is not copied

The package holds no OMG files: no grammar, no pictures, no text from the specification. The shapes are drawn with
draw.io's own shapes and with small stencils written for this library, in one generator (`build/build_library.py`).
The palettes by diagram type (`libraries/by-diagram/`) are the same shapes again, copied by the generator: they add
no source.
OMG's pictures are named by file name only. To compare, fetch them from OMG's repository (see `README.md`, *Check it*).

## Open OMG issues that may change shapes

SYSML2-59 and SYSML21-64 (open) and SYSML2-63 (closed) concern clause 8.2.3. If SysML 2.1 changes a shape, the
generator is updated and the comparison run again.

## Trademarks

OMG®, SysML® and Systems Modeling Language™ are trademarks of Object Management Group, Inc. draw.io is a trademark of
JGraph Ltd. This library is not a product of, and is not endorsed by, the Object Management Group.
