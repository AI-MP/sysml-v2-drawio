# OMG's files go here

Not shipped: get them from OMG's repository to check the library yourself.

```
git clone https://github.com/Systems-Modeling/SysML-v2-Release
git -C SysML-v2-Release checkout 9546486f49f704d1df092e3f252f4fcfbce534dd
```

| Copy | To |
|---|---|
| `SysML-v2-Release/bnf/SysML-graphical-bnf.kgbnf` | `build/reference/omg-bnf/` |
| `SysML-v2-Release/bnf/images/*.svg` | `build/reference/omg-bnf-images/` |

The grammar must have SHA-256 `273eed9d4ada36f10de7d1fa816e66af5bd8796159797e1d892f8eff06516c97`. Then
`python build/build_library.py` checks every trace and writes `build/traceability.csv`.
