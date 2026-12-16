# SysML v2 Shape Library for draw.io

196 shapes for drawing SysML v2 diagrams in [draw.io](https://www.drawio.com), drawn the way the OMG specification
draws them (SysML 2.0, clause 8.2.3, Graphical Notation). Every shape is traced to the OMG picture it follows.
Free to use, also commercially: Apache-2.0. By [AI Marketplace](https://www.ki-marktplatz.com).

![draw.io with the SysML v2 palettes: shapes dragged in, a starter diagram, the shape data of a part](previews/demo.gif)

## Open it in one click

| | |
|---|---|
| **The library as 7 palettes** | [Open in draw.io](https://app.diagrams.net/?splash=0&clibs=Uhttps%3A%2F%2Fraw.githubusercontent.com%2FAI-MP%2Fsysml-v2-drawio%2Fv1.0.0%2Flibraries%2FSysML-v2-1-Structure.xml;Uhttps%3A%2F%2Fraw.githubusercontent.com%2FAI-MP%2Fsysml-v2-drawio%2Fv1.0.0%2Flibraries%2FSysML-v2-2-Behaviour.xml;Uhttps%3A%2F%2Fraw.githubusercontent.com%2FAI-MP%2Fsysml-v2-drawio%2Fv1.0.0%2Flibraries%2FSysML-v2-3-Requirements.xml;Uhttps%3A%2F%2Fraw.githubusercontent.com%2FAI-MP%2Fsysml-v2-drawio%2Fv1.0.0%2Flibraries%2FSysML-v2-4-Relationships.xml;Uhttps%3A%2F%2Fraw.githubusercontent.com%2FAI-MP%2Fsysml-v2-drawio%2Fv1.0.0%2Flibraries%2FSysML-v2-5-Occurrences.xml;Uhttps%3A%2F%2Fraw.githubusercontent.com%2FAI-MP%2Fsysml-v2-drawio%2Fv1.0.0%2Flibraries%2FSysML-v2-6-Views.xml;Uhttps%3A%2F%2Fraw.githubusercontent.com%2FAI-MP%2Fsysml-v2-drawio%2Fv1.0.0%2Flibraries%2FSysML-v2-7-Templates.xml) |
| **The library as one palette** | [Open in draw.io](https://app.diagrams.net/?splash=0&clibs=Uhttps%3A%2F%2Fraw.githubusercontent.com%2FAI-MP%2Fsysml-v2-drawio%2Fv1.0.0%2Flibrary-single%2FSysML-v2.xml) |
| **The Mars rover example, with the 7 palettes** | [Open in draw.io](https://app.diagrams.net/?splash=0&clibs=Uhttps%3A%2F%2Fraw.githubusercontent.com%2FAI-MP%2Fsysml-v2-drawio%2Fv1.0.0%2Flibraries%2FSysML-v2-1-Structure.xml;Uhttps%3A%2F%2Fraw.githubusercontent.com%2FAI-MP%2Fsysml-v2-drawio%2Fv1.0.0%2Flibraries%2FSysML-v2-2-Behaviour.xml;Uhttps%3A%2F%2Fraw.githubusercontent.com%2FAI-MP%2Fsysml-v2-drawio%2Fv1.0.0%2Flibraries%2FSysML-v2-3-Requirements.xml;Uhttps%3A%2F%2Fraw.githubusercontent.com%2FAI-MP%2Fsysml-v2-drawio%2Fv1.0.0%2Flibraries%2FSysML-v2-4-Relationships.xml;Uhttps%3A%2F%2Fraw.githubusercontent.com%2FAI-MP%2Fsysml-v2-drawio%2Fv1.0.0%2Flibraries%2FSysML-v2-5-Occurrences.xml;Uhttps%3A%2F%2Fraw.githubusercontent.com%2FAI-MP%2Fsysml-v2-drawio%2Fv1.0.0%2Flibraries%2FSysML-v2-6-Views.xml;Uhttps%3A%2F%2Fraw.githubusercontent.com%2FAI-MP%2Fsysml-v2-drawio%2Fv1.0.0%2Flibraries%2FSysML-v2-7-Templates.xml#Uhttps%3A%2F%2Fraw.githubusercontent.com%2FAI-MP%2Fsysml-v2-drawio%2Fv1.0.0%2Fexamples%2FMars-rover.drawio) |

The links open app.diagrams.net with the files of release v1.0.0 from this repository: nothing to install, no
account. draw.io keeps the palettes for your next visit.

## Other ways to load it

| Where | How |
|---|---|
| draw.io Desktop, app.diagrams.net | Download the files, then **File › Open Library from › Device…** and pick the 7 files in `libraries/`, *or* the one file in `library-single/`. Not both: every shape would show twice |
| By URL | **File › Open Library from › URL** and a file's raw address, e.g. `https://raw.githubusercontent.com/AI-MP/sysml-v2-drawio/v1.0.0/libraries/SysML-v2-1-Structure.xml` |
| Confluence, Jira (draw.io app) | An administrator adds the files under draw.io Configuration › Custom Libraries. Not tested yet: tell us if it works for you |

Tested with draw.io 32.7.4: every file loads in the editor, from a file and by URL, and every shape decodes.

## The palettes

| # | Palette | Shapes | Covers |
|---|---|---|---|
| 1 | [Structure](previews/palette-1-structure.png) | 53 | Packages, part/attribute/port/item/interface/connection/enum/allocation (definition, usage, reference), variation, ports on each border × in/out/inout, reference and conjugated ports, proxy, n-ary connection, comments |
| 2 | [Behaviour](previews/palette-2-behaviour.png) | 46 | Actions, parameters on each border, start/done/terminate, fork/join/decide/merge, accept/send, assign, if, loops, swimlanes, calculations, states (entry/do/exit), successions, flows, transitions |
| 3 | [Requirements](previews/palette-3-requirements.png) | 35 | Requirements (satisfy, verify), constraints (assume/require/assert), concerns, stakeholders, use cases, actors, subjects, verification and analysis cases |
| 4 | [Relationships](previews/palette-4-relationships.png) | 26 | Specialization, typing, subsetting, redefinition, memberships, imports, dependencies (n-ary), connections, interfaces, binding, flow, allocate, perform, exhibit, annotation |
| 5 | [Occurrences](previews/palette-5-occurrences.png) | 15 | Occurrences, individuals, snapshots, timeslices, events, portions, lifelines, messages, sequence successions |
| 6 | [Views](previews/palette-6-views.png) | 14 | View frames, views and viewpoints, expose, metadata, user-defined keywords, textual representation |
| 7 | [Templates](previews/palette-7-templates.png) | 8 | Connected starter diagrams: part decomposition, interconnection, action flow, state machine, requirements, use cases, sequence, packages |

*flow* is in Behaviour and in Relationships, so the single palette has 196 shapes and the 7 palettes 197. Every shape, with its OMG
picture and sub-clause: [docs/coverage.md](docs/coverage.md).

## The example

`examples/Mars-rover.drawio`: a Mars rover on three pages, drawn only with shapes from the library.

![A Mars rover drawn with the library: decomposition and interconnection](previews/example-1-structure.png)

| [Structure](previews/example-1-structure.png) | [Behaviour](previews/example-2-behaviour.png) | [Requirements and use cases](previews/example-3-requirements.png) |
|---|---|---|
| Decomposition, parts with ports, flows | State machine, action flow | Requirements with satisfy and verify, use cases |

## How the shapes work

- **Look:** a definition has square corners, a usage rounded ones, a reference is dashed. The `«keyword»` stands above
  the bold name; compartments sit under a line with an *italic* title. Line labels sit above the line.
- **Shape data** (draw.io: *Edit Data*): every shape carries `kind` (e.g. `part_def`, `satisfy`) and `library`
  (this library and its version), and, where one applies, `metaclass` (the SysML v2 metaclass, e.g. `PartDefinition`).
  Drawing aids (swimlane, actor or subject link) have no single metaclass. A tool that reads the drawing can tell a
  part from a port without guessing from the picture.
- **Ports and parameters:** the arrow shows the direction (no arrow: no direction), so a parameter's label is just
  `name : Type`. `~` before the type is a conjugated port. A dotted port is a reference to a port of a nested part.
- **Nesting:** part, action, state, use case and package are containers: drop shapes into them.
- **Templates:** the shapes in palette 7 are connected; drag one in and rename.

## Fidelity

Per shape, the first code in [docs/coverage.md](docs/coverage.md):

| Code | Meaning | Shapes |
|---|---|---|
| `=` | Drawn as the OMG picture | 157 |
| C | Composed only from OMG pictures (examples, templates) | 10 |
| I | Our interpretation where OMG leaves a choice open (I1 port direction per border, I2 conjugation `~`, I3 picture not referred to by the grammar, I4 keyword variant) | 21 |
| D | Approximation, because draw.io cannot draw the OMG picture | 8 |

| Deviation | OMG | Here |
|---|---|---|
| D1 Typing, reference subsetting, redefinition | Triangle head with 2 dots, 4 dots or a bar | Triangle head plus a separate mark near the head. On long, vertical or bent lines the mark can sit off the head |
| D4 Portion end | Filled circle with a wedge cut out (◖) | Filled circle |
| D5 Flow or message on a connection | A small arrow that is part of the connection | A small shape you place on the line; it does not move with it |
| D7 Info compartment | Only the inner corner rounded | All corners rounded |
| D8 View frame | Right-hand corners and tab corner rounded | draw.io's UML frame (square corners, cut tab corner) |

Notation choices: a transition label may leave out the effect, as the textual grammar allows. Concise keywords
(*individual def*, *satisfy requirement*, …) are conventions (I4). `#Safety def` alone needs `Safety` to be semantic
metadata. The dashed attribute and the event cross follow OMG pictures the grammar does not use: extensions (I3).

Not drawn: 76 of the 272 pictures the grammar refers to, 54 of them compartments
(you type compartments as text in the box), and the full declaration syntax (alias, prefixes) in the name compartment.
Coverage counts the OMG pictures the shapes follow; it does not measure the conformance of a tool or a model. The
[whitepaper](docs/SysML-v2-Shape-Library-for-drawio_Whitepaper_v1.0.0.pdf) lists every OMG picture that is not used, and why.

## How it was made

The shapes, the generator and the checks were written with an AI coding assistant (Claude Code, by Anthropic),
directed and reviewed by engineers at AI Marketplace. Every shape was then set side by side with its OMG picture and
reviewed, by an AI reviewer (Codex, by OpenAI) and by our engineers. A second review checked the text in the shapes
and their metaclass tags against the grammar. What both found was fixed before this release.
The whitepaper describes the sources, the method and every check.

## Check it yourself

| Step | How |
|---|---|
| 1. Files | `sha256sum -c CHECKSUMS.sha256` |
| 2. OMG's sources | Clone `github.com/Systems-Modeling/SysML-v2-Release`, check out `9546486f49f7`. `bnf/SysML-graphical-bnf.kgbnf` must have SHA-256 `273eed9d4ada36f10de7d1fa816e66af5bd8796159797e1d892f8eff06516c97` (CRLF line ends) or `f70506f9f0b89b473cb46cb37115216dfb309940d227ee1b8be1f9cfbbd0983e` (LF) |
| 3. Rebuild and trace | Copy the grammar into `build/reference/omg-bnf/` and `bnf/images` into `build/reference/omg-bnf-images/`, then `python build/build_library.py` (Python 3.12). It checks every trace against OMG's files and writes the libraries under `build/`; with zlib 1.3.1 they are byte-identical to `libraries/` |
| 4. Compare | `build/tools/crops.py` cuts each shape out of the overview, `build/tools/compare.cjs` sets it next to its OMG pictures (needs draw.io Desktop, Pillow, Node with Playwright) |
| 5. Load | `node build/tools/verify.cjs <draw.io webapp folder> libraries out.png` loads every shape in draw.io's own editor; `build/tools/url_test.cjs` (same arguments) loads the libraries by URL, as a one-click link does |

## Licence and credit

- **Apache-2.0** ([LICENSE](LICENSE)): use it, change it, pass it on, also in commercial work. If you pass the library
  on, keep `LICENSE` and `NOTICE` with it. The diagrams you draw with it are yours: they need no credit.
- **The whitepaper** is CC BY 4.0. To cite the library, see [CITATION.cff](CITATION.cff).
- The names and logos of AI Marketplace and TESSA are not covered by either licence.
- **OMG material:** this repository holds no OMG files. The shapes are drawn with draw.io's own shapes and with small
  stencils written for this library; OMG's pictures are named by file name only. See [SOURCES.md](SOURCES.md).
- OMG®, SysML® and Systems Modeling Language™ are trademarks of Object Management Group, Inc. draw.io is a trademark
  of JGraph Ltd. This library is not a product of, and is not endorsed by, the Object Management Group.

## Feedback

[Open an issue](../../issues/new/choose) if a shape differs from the specification, or if the library does not work in
your draw.io (Desktop, web, Confluence, Jira, VS Code).

## What is in this repository

| Path | What |
|---|---|
| `libraries/` | The library as 7 palettes |
| `library-single/SysML-v2.xml` | The same shapes as one palette |
| `examples/` | The Mars rover example |
| `previews/` | The pictures in this README |
| `docs/` | The whitepaper (PDF), the coverage list, the trace as CSV, every shape on one page (`.drawio`, `.png`) |
| `build/` | The generator and the check tools |
| `SOURCES.md` | The sources, their versions and rights |
| `CHANGELOG.md`, `VERSION`, `CHECKSUMS.sha256` | Release history, version, SHA-256 of every released file |

---

AI Marketplace | [www.ki-marktplatz.com](https://www.ki-marktplatz.com)
