"""Traceability: each library shape → the OMG pictures it re-draws (SysML-v2-Release, bnf/images).

The graphical BNF (OMG SysML 2.0, clause 8.2.3; file bnf/SysML-graphical-bnf.kgbnf) names one picture per
production. Each shape below lists the pictures it follows. A note code says how close it is (NOTES).
build_library.py checks the map against OMG's files and writes traceability.csv.
"""

from __future__ import annotations

import csv
import re
from pathlib import Path

NOTES = {
    "=": "Drawn as the OMG picture.",
    "C": "Composed: an example or template built only from the listed OMG pictures.",
    "D1": "Approximation: triangle + a separate mark for the dots or bar (no such arrowhead in draw.io).",
    "D4": "Approximation: portion end as a filled circle (draw.io has no ◖ end).",
    "D5": "Approximation: the small arrow on a connection is a separate shape, not part of the line.",
    "D7": "Approximation: the info compartment rounds every corner; OMG rounds only the inner one.",
    "D8": "Approximation: the view frame is draw.io's UML frame (square corners, cut tab corner); OMG rounds the "
          "frame's right-hand corners and the tab's corner.",
    "I1": "Interpretation: OMG pictures the arrows (pdh/pdv); which arrow means in or out on which border is ours "
          "(the arrow points into the owner for in, out of it for out).",
    "I2": "Interpretation: conjugation shown by ~ before the port type, as in the textual notation; no own picture.",
    "I3": "Extension: a picture in OMG's bnf/images that no grammar production refers to (not normative).",
    "I4": "Keyword variant: the OMG picture with another keyword in the name compartment (allowed by its prefix rule).",
}

#: title → (OMG pictures, note code)
OMG: dict[str, tuple[list[str], str]] = {
    # 1 Structure
    "package (name in tab)": (["package-with-name-in-tab"], "="),
    "package (name inside)": (["package-with-name-inside"], "="),
    "part def": (["part-def"], "="),
    "part def with compartments": (["part-def", "attributes-compartment", "parts-compartment", "ports-compartment"], "="),
    "part": (["part"], "="),
    "part with compartments": (["part", "attributes-compartment", "parts-compartment"], "="),
    "part (reference)": (["part-ref"], "="),
    "attribute def": (["attribute-def"], "="),
    "attribute": (["attribute"], "="),
    "port def": (["port-def", "directed-features-compartment"], "="),
    "port (no direction)": (["port-l-1"], "="),
    "port · left border · in": (["port-l-1", "pdh-2"], "I1"),
    "port · left border · out": (["port-l-1", "pdh-3"], "I1"),
    "port · left border · inout": (["port-l-1", "pdh-1"], "="),
    "port · right border · in": (["port-r-1", "pdh-3"], "I1"),
    "port · right border · out": (["port-r-1", "pdh-2"], "I1"),
    "port · right border · inout": (["port-r-1", "pdh-1"], "="),
    "port · top border · in": (["port-t-1", "pdv-3"], "I1"),
    "port · top border · out": (["port-t-1", "pdv-2"], "I1"),
    "port · top border · inout": (["port-t-1", "pdv-1"], "="),
    "port · bottom border · in": (["port-b-1", "pdv-2"], "I1"),
    "port · bottom border · out": (["port-b-1", "pdv-3"], "I1"),
    "port · bottom border · inout": (["port-b-1", "pdv-1"], "="),
    "port (reference, on a nested part) · dotted": (["port-l-2", "pdh-2"], "I1"),
    "port (reference) · right border · dotted": (["port-r-2", "pdh-2"], "I1"),
    "port (reference) · top border · dotted": (["port-t-2", "pdv-3"], "I1"),
    "port (reference) · bottom border · dotted": (["port-b-2", "pdv-3"], "I1"),
    "port, conjugated (~)": (["port-l-1", "pdh-2"], "I2"),
    "port (large, name inside)": (["port-l-3"], "="),
    "part with ports (example)": (["part", "port-l-1", "port-r-1", "pdh-2"], "C"),
    "item def": (["item-def"], "="),
    "item": (["item"], "="),
    "interface def": (["interface-def", "ends-compartment"], "="),
    "connection def": (["connection-def"], "="),
    "enum def": (["enumeration-def", "enums-compartment"], "="),
    "comment": (["comment-without-keyword"], "="),
    "documentation": (["documentation-node"], "="),
    "comment with keyword": (["comment-with-keyword"], "="),
    "package (imported)": (["imported-package-with-name-in-tab"], "="),
    "package (imported, name inside)": (["imported-package-with-name-inside"], "="),
    "variation part def": (["part-def", "variants-compartment"], "I4"),
    "attribute (reference)": (["attribute-ref"], "I3"),
    "port (as a box)": (["port-usage"], "="),
    "item (reference)": (["item-ref"], "="),
    "interface (as a box)": (["interface"], "="),
    "connection (as a box)": (["connection"], "="),
    "n-ary connection dot": (["n-ary-connection-dot"], "="),
    "proxy (feature on a border)": (["proxy-v-1", "proxy-h-1"], "="),
    "enum (usage)": (["enumeration"], "="),
    "flow def": (["flow-def"], "="),
    "flow (as a box)": (["flow-node"], "="),
    "allocation def": (["allocation-def"], "="),
    "allocation (as a box)": (["allocation"], "="),
    # 2 Behaviour
    "action def": (["action-def"], "="),
    "action": (["action"], "="),
    "perform action": (["perform-action-usage"], "="),
    "start": (["start-node"], "="),
    "done": (["done-node"], "="),
    "terminate": (["terminate-node"], "="),
    "fork": (["fork-node"], "="),
    "join": (["join-node"], "="),
    "decide": (["decision-node"], "="),
    "merge": (["merge-node"], "="),
    "accept action": (["accept-action-node"], "="),
    "send action": (["send-action-node"], "="),
    "state def": (["state-def"], "="),
    "state": (["state"], "="),
    "state with actions": (["state", "state-actions-compartment"], "="),
    "exhibit state": (["exhibit-state-usage"], "="),
    "succession": (["aflow-succession"], "="),
    "succession with guard": (["aflow-succession"], "="),
    "flow": (["flow"], "="),
    "succession flow": (["succession-flow"], "="),
    "transition": (["transition-1"], "="),
    "action (reference)": (["action-ref"], "="),
    "parameter · left border · in": (["param-l-1", "pdh-2"], "I1"),
    "parameter · right border · out": (["param-r-1", "pdh-2"], "I1"),
    "parameter · top border · in": (["param-t-1", "pdv-3"], "I1"),
    "parameter · bottom border · out": (["param-b-1", "pdv-3"], "I1"),
    "parameter · left border · inout": (["param-l-1", "pdh-1"], "="),
    "action with parameters (example)": (["action", "param-l-1", "param-r-1", "pdh-2"], "C"),
    "assign action": (["assign-action-node"], "="),
    "if action": (["if-else-action-node", "if-condition", "then-body", "else-body"], "="),
    "while loop": (["while-loop-action-node", "while-condition", "loop-body", "until-condition"], "="),
    "for loop": (["for-loop-action-node", "iteration", "loop-body"], "="),
    "swimlane": (["swimlane"], "="),
    "calc def": (["calc-def", "parameters-compartment", "result-compartment"], "="),
    "calc": (["calc"], "="),
    "state (reference)": (["state-ref"], "="),
    "entry (where the state machine starts)": (["entry-action-1"], "="),
    "entry action": (["entry-action-2"], "="),
    "do action": (["do-action"], "="),
    "exit action": (["exit-action"], "="),
    "transition from a decision": (["transition-2"], "="),
    "else branch": (["else-branch"], "="),
    "succession between states": (["st-succession-1"], "="),
    "succession between states (dashed)": (["st-succession-2"], "="),
    "binding (action parameters)": (["binding-connection"], "="),
    "flow on a connection": (["flow-on-connection", "flow-node-r"], "D5"),
    # 3 Requirements
    "requirement def": (["requirement-def"], "="),
    "requirement def with doc": (["requirement-def", "documentation-compartment", "attributes-compartment",
                                 "require-constraints-compartment"], "="),
    "requirement": (["requirement", "documentation-compartment"], "="),
    "constraint def": (["constraint-def"], "="),
    "constraint": (["constraint"], "="),
    "constraint (reference)": (["constraint-ref"], "="),
    "use case def": (["use-case-def"], "="),
    "use case": (["use-case"], "="),
    "actor": (["actor-1"], "="),
    "subject": (["subject"], "="),
    "verification def": (["verification-def"], "="),
    "verification": (["verification"], "="),
    "satisfy": (["satisfy-edge"], "="),
    "verify": (["verify-relationship"], "="),
    "include use case": (["include-use-case-relationship"], "="),
    "actor or subject link": (["distinguished-parameter-link"], "="),
    "requirement (reference)": (["requirement-ref"], "="),
    "satisfy requirement (as a box)": (["satisfy-requirement-usage"], "="),
    "concern def": (["concern-def"], "="),
    "concern": (["concern"], "="),
    "stakeholder": (["stakeholder"], "="),
    "frame concern": (["frame-concern-node"], "="),
    "assume constraint": (["assume-constraint-node"], "="),
    "require constraint": (["require-constraint-node"], "="),
    "assert constraint": (["assert-constraint-node"], "="),
    "verify requirement": (["verify-requirement-node"], "="),
    "analysis def": (["analysis-def", "objective-compartment"], "="),
    "analysis": (["analysis"], "="),
    "include use case (as a box)": (["include-use-case-usage"], "="),
    "actor (as a box)": (["actor-2"], "="),
    "frame": (["frame-relationship", "frame-edge"], "="),
    "assume": (["assume-edge"], "="),
    "require": (["require-edge"], "="),
    "assert": (["assert-edge"], "="),
    "concern–stakeholder link": (["concern-stakeholder-link"], "="),
    # 4 Relationships
    "subclassification (specializes)": (["subclassification"], "="),
    "defined by (feature typing) ≈": (["definition"], "D1"),
    "subsetting": (["subsetting"], "="),
    "reference subsetting ≈": (["reference-subsetting"], "D1"),
    "redefinition ≈": (["redefinition"], "D1"),
    "composite membership (owner → part)": (["composite-feature-membership"], "="),
    "reference membership (owner → ref)": (["noncomposite-feature-membership"], "="),
    "owned membership (namespace → member)": (["owned-membership"], "="),
    "import": (["import"], "="),
    "dependency": (["binary-dependency"], "="),
    "connection": (["connection-graphical-1"], "="),
    "interface": (["interface-connection"], "="),
    "binding": (["binding-connection"], "="),
    "allocate": (["allocate-relationship"], "="),
    "perform": (["perform-edge"], "="),
    "exhibit": (["exhibit-edge"], "="),
    "annotation (comment link)": (["annotation-link"], "="),
    "unowned membership (namespace → member)": (["unowned-membership"], "="),
    "import all members (::*)": (["top-level-import"], "="),
    "import recursively (::**)": (["recursive-import"], "="),
    "n-ary dependency dot": (["n-ary-association-dot"], "="),
    "n-ary dependency · client link": (["n-ary-dependency-client-link"], "="),
    "n-ary dependency · supplier link": (["n-ary-dependency-supplier-link"], "="),
    "connection def (as a line)": (["connection-def-graphical-1"], "="),
    "connection def (as a line, directed)": (["connection-def-graphical-2"], "="),
    # 5 Occurrences
    "occurrence def": (["occurrence-def"], "="),
    "occurrence": (["occurrence"], "="),
    "occurrence (reference)": (["occurrence-ref"], "="),
    "individual def": (["occurrence-def"], "I4"),
    "snapshot": (["snapshot"], "="),
    "timeslice": (["timeslice"], "="),
    "event occurrence def": (["event-occurrence-def"], "="),
    "event occurrence": (["event-occurrence"], "="),
    "portion (occurrence ◖— snapshot/timeslice) ≈": (["portion-relationship"], "D4"),
    "lifeline": (["sq-part", "lifeline"], "="),
    "event on a lifeline": (["sq-ev-occurrence-label"], "I3"),
    "message": (["message"], "="),
    "event (occurrence → event)": (["event-edge"], "="),
    "succession (sequence)": (["sq-succession"], "="),
    "message on a connection": (["message-node-r"], "D5"),
    # 6 Views
    "view frame": (["framed-view"], "D8"),
    "view frame with info compartments": (["framed-view", "view-frame-info-compartment-bl",
                                           "view-frame-info-compartment-br"], "D7 D8"),
    "view def": (["view-def"], "="),
    "view": (["view"], "="),
    "viewpoint def": (["viewpoint-def"], "="),
    "viewpoint": (["viewpoint"], "="),
    "expose": (["expose-r"], "="),
    "expose all members (::*)": (["toplevel-expose-r"], "="),
    "expose recursively (::**)": (["recursive-expose-r"], "="),
    "metadata def": (["metadata-def"], "="),
    "metadata (on an element)": (["metadata-feature-annotation-node"], "="),
    "def with a user keyword (#)": (["extended-def"], "="),
    "usage with a user keyword (#)": (["extended-usage"], "="),
    "textual representation": (["textual-representation-node"], "="),
    # 7 Templates
    "template · part decomposition": (["part-def", "part", "composite-feature-membership"], "C"),
    "template · interconnection (parts, ports, flow)": (["part", "port-l-1", "port-r-1", "pdh-2",
                                                         "connection-graphical-1", "flow-on-connection", "flow-node-r"], "C"),
    "template · action flow": (["start-node", "action", "decision-node", "merge-node", "done-node",
                                "aflow-succession", "else-branch"], "C"),
    "template · state machine": (["state-def", "state", "start-node", "st-succession-1", "transition-1",
                                  "state-actions-compartment"], "C"),
    "template · requirement with satisfy and verify": (["requirement", "documentation-compartment", "part",
                                                        "verification", "satisfy-edge", "verify-relationship"], "C"),
    "template · use cases": (["actor-1", "use-case", "subject", "distinguished-parameter-link",
                              "include-use-case-relationship"], "C"),
    "template · sequence (messages between lifelines)": (["sq-part", "lifeline", "message"], "C"),
    "template · packages with import": (["package-with-name-in-tab", "part-def", "action-def", "import"], "C"),
}


def grammar_index(grammar: Path) -> dict[str, tuple[str, str]]:
    """picture → (sub-clause, production) for every picture the grammar refers to."""
    clause = rule = ""
    out: dict[str, tuple[str, str]] = {}
    for ln in grammar.read_text(encoding="utf-8").splitlines():
        m = re.match(r"//\s*Clause (8\.2\.3[.\d]*)", ln)
        if m:
            clause = m.group(1)
        m = re.match(r"^([a-z][\w-]*)\s*=", ln)
        if m:
            rule = m.group(1)
        for pic in re.findall(r"images/([\w-]+)\.svg", ln):
            out.setdefault(pic, (clause, rule))
    return out


def _data(cell: str, name: str) -> str:
    m = re.search(rf'\b{name}="([^"]*)"', cell)
    return m.group(1) if m else ""


def rows(palettes, grammar: Path, images: Path) -> list[dict[str, str]]:
    """One row per shape. Raises if a shape is not mapped or names a picture OMG does not have."""
    index = grammar_index(grammar)
    have = {p.stem for p in images.glob("*.svg")}
    errors: list[str] = []
    out: list[dict[str, str]] = []
    for pal in palettes:
        for e in pal.entries:
            if e.title not in OMG:
                errors.append(f"not mapped: {e.title}")
                continue
            pics, note = OMG[e.title]
            missing = [p for p in pics if p not in have]
            if missing:
                errors.append(f"{e.title}: no such OMG picture {missing}")
            unref = [p for p in pics if p not in index]
            if unref and "I3" not in note.split():
                errors.append(f"{e.title}: {unref} not in the grammar, note must be I3")
            clauses = sorted({index[p][0] for p in pics if p in index}, key=lambda c: [int(x) for x in c.split(".")])
            out.append({
                "palette": pal.name.replace("SysML v2 · ", ""),
                "shape": e.title,
                "kind": _data(e.cells[0], "kind"),
                "metaclass": _data(e.cells[0], "metaclass"),
                "omg_pictures": " ".join(pics),
                "clauses": " ".join(clauses) or "8.2.3 (images only)",
                "productions": " ".join(dict.fromkeys(index[p][1] for p in pics if p in index)),
                "note": note,
            })
    if errors:
        raise SystemExit("traceability check failed:\n  " + "\n  ".join(errors))
    return out


def write_csv(rows_: list[dict[str, str]], out: Path) -> Path:
    with out.open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows_[0]))
        w.writeheader()
        w.writerows(rows_)
    return out
