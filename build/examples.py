#!/usr/bin/env python3
"""Build the example diagram: a Mars rover drawn with the library's own shapes, one page per view.

    python examples.py          (after build_library.py)

Writes examples/Mars-rover.drawio (3 pages: structure, behaviour, requirements and use cases). Every shape is made
by the same functions as the library, so it carries the same style and shape data (kind, metaclass, library).
"""
from __future__ import annotations

import html
from pathlib import Path

from build_library import (DASH, DIAMOND, DONE, DOWN, ENTRY_BOTTOM, ENTRY_LEFT, ENTRY_TOP, EXIT_BOTTOM, EXIT_RIGHT,
                           EXIT_TOP, ACTOR, NO_HEADS, OPEN, START, COMPOSITE, flow_on_connection, link, node, view_frame,
                           port_style, vertex)

HERE = Path(__file__).resolve().parent
OUT = HERE / "examples" / "Mars-rover.drawio"


def frame(cid: str, name: str, w: float, h: float) -> list[str]:
    """The view frame around a page: «view» and the view's name in the tab (view-frame-name-compartment)."""
    return view_frame(cid, f"«view» {name}", 0, 0, w, h, tab_w=200)


def port(cid: str, name: str, parent: str, side: str, direction: str, at: float) -> str:
    x, y = {"left": (0, at), "right": (1, at), "top": (at, 0), "bottom": (at, 1)}[side]
    return vertex(cid, name, port_style(side, direction), x, y, 14, 14, parent=parent, relative=True, offset=(-7, -7),
                  kind="port", metaclass="PortUsage")


def structure() -> list[str]:
    c = [*frame("f", "roverStructure", 900, 640)]
    # Decomposition: the rover and its four subsystems.
    c.append(node("rv", "part def", "MarsRover", 355, 50, 190, usage=False, kind="part_def", metaclass="PartDefinition",
                  compartments=[("attributes", ["mass : MassValue", "maxSpeed : SpeedValue"])], h=90))
    subs = (("pw", "power : PowerSystem"), ("mo", "mobility : Mobility"), ("na", "navigation : Navigation"),
            ("sc", "science : SciencePayload"))
    for i, (cid, name) in enumerate(subs):
        c.append(node(cid, "part", name, 40 + i * 215, 200, 180, kind="part", metaclass="PartUsage"))
        c.append(link(f"d{cid}", "", COMPOSITE, "rv", cid, kind="composition", metaclass="FeatureMembership", at=DOWN))
    # Interconnection: power and commands flow into mobility.
    c += [
        node("ic", "part", "rover : MarsRover", 40, 300, 820, 300, kind="part", metaclass="PartUsage", container=True),
        node("ipw", "part", "power : PowerSystem", 70, 50, 190, 80, kind="part", metaclass="PartUsage", parent="ic",
             container=True),
        port("ipw-o", "powerOut", "ipw", "right", "out", 0.5),
        node("ina", "part", "navigation : Navigation", 70, 180, 190, 80, kind="part", metaclass="PartUsage", parent="ic",
             container=True),
        port("ina-o", "driveCmd", "ina", "right", "out", 0.5),
        node("imo", "part", "mobility : Mobility", 560, 50, 200, 200, kind="part", metaclass="PartUsage", parent="ic",
             container=True),
        port("imo-p", "powerIn", "imo", "left", "in", 0.2),
        port("imo-c", "cmdIn", "imo", "left", "in", 0.85),
        *flow_on_connection("f1", "«flow» power", "ipw-o", "imo-p", parent="ic"),
        *flow_on_connection("f2", "«flow» driveCommand", "ina-o", "imo-c", parent="ic"),
    ]
    return c


def behaviour() -> list[str]:
    c = [*frame("f", "roverBehaviour", 900, 640)]
    trans = dict(kind="transition", metaclass="TransitionUsage", parent="sm")
    c += [
        node("sm", "state def", "RoverModes", 40, 50, 560, 300, usage=False, kind="state_def", metaclass="StateDefinition",
             container=True),
        vertex("s0", "", START, 25, 90, 20, 20, parent="sm", kind="start", metaclass="ActionUsage"),
        node("idle", "state", "idle", 90, 60, 130, 80, kind="state", metaclass="StateUsage", parent="sm"),
        node("drv", "state", "driving", 380, 60, 150, 80, kind="state", metaclass="StateUsage", parent="sm",
             compartments=[("state actions", ["do followRoute;"])]),
        node("chg", "state", "charging", 90, 200, 130, 80, kind="state", metaclass="StateUsage", parent="sm"),
        node("safe", "state", "safe", 380, 200, 150, 80, kind="state", metaclass="StateUsage", parent="sm",
             compartments=[("state actions", ["entry stopMotors;"])]),
        link("t0", "", OPEN, "s0", "idle", kind="succession", metaclass="SuccessionAsUsage", parent="sm"),
        link("t1", "go [batteryFraction &gt; 0.20]", OPEN, "idle", "drv", **trans,
             at="exitX=1;exitY=0.3;exitDx=0;exitDy=0;entryX=0;entryY=0.3;entryDx=0;entryDy=0;verticalAlign=bottom"),
        link("t2", "arrived", OPEN, "drv", "idle", **trans,
             at="exitX=0;exitY=0.75;exitDx=0;exitDy=0;entryX=1;entryY=0.75;entryDx=0;entryDy=0;verticalAlign=bottom"),
        link("t3", "lowBattery", OPEN, "idle", "chg", **trans,
             at="exitX=0.3;exitY=1;exitDx=0;exitDy=0;entryX=0.3;entryY=0;entryDx=0;entryDy=0;align=right;spacingRight=4"),
        link("t4", "charged", OPEN, "chg", "idle", **trans,
             at="exitX=0.7;exitY=0;exitDx=0;exitDy=0;entryX=0.7;entryY=1;entryDx=0;entryDy=0;align=left;spacingLeft=4"),
        link("t5", "fault / halt", OPEN, "drv", "safe", **trans, at=f"{DOWN};align=left;spacingLeft=4"),
    ]
    # The action that 'driving' performs.
    dash = dict(kind="succession", metaclass="SuccessionAsUsage", dashed=DASH)
    branch = dict(dash, metaclass="TransitionUsage")  # a guarded or else branch out of a decision
    c += [
        node("ad", "action def", "FollowRoute", 40, 380, 820, 230, usage=False, kind="action_def",
             metaclass="ActionDefinition", container=True),
        vertex("a0", "", START, 20, 115, 20, 20, parent="ad", kind="start", metaclass="ActionUsage"),
        node("plan", "action", "planSegment", 80, 100, 140, 50, kind="action", metaclass="ActionUsage", parent="ad"),
        vertex("dec", "", DIAMOND, 260, 110, 30, 30, parent="ad", kind="decide", metaclass="DecisionNode"),
        node("avoid", "action", "avoidObstacle", 340, 55, 150, 50, kind="action", metaclass="ActionUsage", parent="ad"),
        node("drive", "action", "driveSegment", 340, 145, 150, 50, kind="action", metaclass="ActionUsage", parent="ad"),
        vertex("mrg", "", DIAMOND, 540, 110, 30, 30, parent="ad", kind="merge", metaclass="MergeNode"),
        node("log", "action", "logPosition", 610, 100, 140, 50, kind="action", metaclass="ActionUsage", parent="ad"),
        vertex("a1", "", DONE, 775, 114, 22, 22, parent="ad", kind="done", metaclass="ActionUsage"),
        link("s1", "", OPEN, "a0", "plan", parent="ad", **dash),
        link("s2", "", OPEN, "plan", "dec", parent="ad", **dash),
        link("s3", "[obstacle]", OPEN, "dec", "avoid", parent="ad", **branch, at=f"{EXIT_TOP};{ENTRY_LEFT}"),
        link("s4", "else", OPEN, "dec", "drive", parent="ad", **branch, at=f"{EXIT_BOTTOM};{ENTRY_LEFT}"),
        link("s5", "", OPEN, "avoid", "mrg", parent="ad", **dash, at=f"{EXIT_RIGHT};{ENTRY_TOP}"),
        link("s6", "", OPEN, "drive", "mrg", parent="ad", **dash, at=f"{EXIT_RIGHT};{ENTRY_BOTTOM}"),
        link("s7", "", OPEN, "mrg", "log", parent="ad", **dash),
        link("s8", "", OPEN, "log", "a1", parent="ad", **dash),
    ]
    return c


def requirements() -> list[str]:
    c = [*frame("f", "roverRequirements", 900, 640)]
    up = "exitX=0.5;exitY=0;exitDx=0;exitDy=0;entryY=1;entryDy=0;entryDx=0;"
    c += [
        node("r1", "requirement", "slope : SlopeRequirement", 60, 60, 240, 90, kind="requirement",
             metaclass="RequirementUsage", compartments=[("doc", ["The rover shall climb slopes<br>of up to 20°."])]),
        node("r2", "requirement", "endurance : EnduranceRequirement", 400, 60, 260, 90, kind="requirement",
             metaclass="RequirementUsage", compartments=[("doc", ["The rover shall drive 4 h<br>on one charge."])]),
        node("p1", "part", "mobility : Mobility", 40, 240, 170, 50, kind="part", metaclass="PartUsage"),
        node("v1", "verification", "slopeTest : SlopeTest", 230, 240, 170, 50, kind="verification",
             metaclass="VerificationCaseUsage"),
        node("p2", "part", "power : PowerSystem", 420, 240, 170, 50, kind="part", metaclass="PartUsage"),
        node("v2", "verification", "enduranceTest : EnduranceTest", 610, 240, 210, 50, kind="verification",
             metaclass="VerificationCaseUsage"),
        link("y1", "«satisfy»", OPEN, "p1", "r1", kind="satisfy", metaclass="SatisfyRequirementUsage", at=up + "entryX=0.3"),
        link("y2", "«verify»", OPEN, "v1", "r1", kind="verify", metaclass="RequirementVerificationMembership",
             at=up + "entryX=0.7"),
        link("y3", "«satisfy»", OPEN, "p2", "r2", kind="satisfy", metaclass="SatisfyRequirementUsage", at=up + "entryX=0.3"),
        link("y4", "«verify»", OPEN, "v2", "r2", kind="verify", metaclass="RequirementVerificationMembership",
             at=up + "entryX=0.7"),
        # Use cases: who uses the rover, for what.
        vertex("op", "operator", ACTOR, 60, 405, 30, 60, kind="actor", metaclass="PartUsage"),
        vertex("sci", "scientist", ACTOR, 60, 525, 30, 60, kind="actor", metaclass="PartUsage"),
        node("u1", "use case", "exploreSite", 220, 410, 190, 50, kind="use_case", metaclass="UseCaseUsage"),
        node("u2", "use case", "collectSample", 220, 530, 190, 50, kind="use_case", metaclass="UseCaseUsage"),
        node("sub", "subject", "rover : MarsRover", 560, 470, 170, 50, kind="subject", metaclass="ReferenceUsage"),
        link("c1", "", NO_HEADS, "op", "u1", kind="connect", metaclass=None),
        link("c2", "", NO_HEADS, "sci", "u2", kind="connect", metaclass=None),
        link("c3", "", NO_HEADS, "u1", "sub", kind="connect", metaclass=None, at="edgeStyle=none"),
        link("c4", "", NO_HEADS, "u2", "sub", kind="connect", metaclass=None, at="edgeStyle=none"),
        link("c5", "«include»", OPEN, "u1", "u2", kind="include", metaclass="IncludeUseCaseUsage", at=DOWN),
    ]
    return c


def page(pid: str, name: str, cells: list[str]) -> str:
    return (f'<diagram id="{pid}" name="{html.escape(name)}"><mxGraphModel grid="1" gridSize="10" page="1" '
            'pageWidth="960" pageHeight="700" background="#ffffff"><root><mxCell id="0"/><mxCell id="1" parent="0"/>'
            + "".join(cells) + "</root></mxGraphModel></diagram>")


def main() -> None:
    OUT.parent.mkdir(exist_ok=True)
    pages = [page("structure", "1 Structure", structure()), page("behaviour", "2 Behaviour", behaviour()),
             page("requirements", "3 Requirements and use cases", requirements())]
    OUT.write_text('<mxfile host="examples.py">' + "".join(pages) + "</mxfile>", encoding="utf-8")
    print(OUT.relative_to(HERE))


if __name__ == "__main__":
    main()
