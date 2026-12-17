#!/usr/bin/env python3
"""Build the SysML v2 shape library for draw.io.

    python build_library.py

Writes:
  libraries/SysML-v2-1-Structure.xml      ┐
  libraries/SysML-v2-2-Behaviour.xml      │
  libraries/SysML-v2-3-Requirements.xml   │ draw.io custom libraries
  libraries/SysML-v2-4-Relationships.xml  │ (File > Open Library from > Device)
  libraries/SysML-v2-5-Occurrences.xml    │
  libraries/SysML-v2-6-Views.xml          │
  libraries/SysML-v2-7-Templates.xml      ┘
  libraries/by-diagram/SysML-v2-D1-Interconnection.xml … D7-General.xml
                                          the same shapes again, one palette per diagram type (DIAGRAMS)
  library-single/SysML-v2.xml             the same shapes as one list
  SysML-v2-shapes-overview.drawio         every shape on one page, captioned
  traceability.csv                        shape -> OMG pictures, sub-clause, production
                                          (only when OMG's files are in reference/)

Source of truth for the look: OMG SysML 2.0, clause 8.2.3 (graphical BNF,
bnf/SysML-graphical-bnf.kgbnf, and its pictures in bnf/images, both in
github.com/Systems-Modeling/SysML-v2-Release). To check every shape against
them, copy the grammar to reference/omg-bnf/ and the pictures to
reference/omg-bnf-images/ (see SOURCES.md).

Ink, fonts and the shape-data keys follow the draw.io export of TESSA
(AI Marketplace), so a diagram drawn with this library reads like a TESSA export.

Every shape carries its kind as shape data (draw.io: Edit Data):
  kind       the element kind (part_def, part, satisfy, ...)
  metaclass  the SysML v2 metaclass (PartDefinition, PartUsage, SatisfyRequirementUsage, ...)
  library    where the shape comes from: this library, its version and AI Marketplace

Each library file names its sidebar section (mxlibrary title). The names are short: draw.io cuts a section name
at about 24 characters and shows no tooltip with the full name, so the credit lives in the shape data instead.
"""
from __future__ import annotations

import base64
import json
import urllib.parse
import zlib
from dataclasses import dataclass, field
from pathlib import Path

HERE = Path(__file__).resolve().parent
VERSION = "1.0.0"
PUBLISHER = "AI Marketplace"
CREDIT = f"SysML v2 Shape Library for draw.io {VERSION} · {PUBLISHER}"  # shape data 'library' of every shape
LIB_DIR = HERE / "libraries"  # A: 7 palettes
SINGLE_DIR = HERE / "library-single"  # B: 1 palette

# ── Look (drawioStyles.ts) ──────────────────────────────────────────────
INK = "#1f1f1f"
PAPER = "#ffffff"
MUTED = "#6b6b6b"
FONT = 11

TEXT = f"html=1;whiteSpace=wrap;fontColor={INK};fontSize={FONT}"
LINE = f"strokeColor={INK}"


# ── draw.io encodings ───────────────────────────────────────────────────
def compress(text: str) -> str:
    """draw.io's Graph.compress: base64(deflateRaw(encodeURIComponent(text)))."""
    data = urllib.parse.quote(text, safe="-_.!~*'()").encode("ascii")
    c = zlib.compressobj(9, zlib.DEFLATED, -15)
    return base64.b64encode(c.compress(data) + c.flush()).decode("ascii")


def stencil(xml: str) -> str:
    """A custom shape embedded in the style (draw.io: Edit Shape)."""
    return f"shape=stencil({compress(xml)})"


def attr(value: str) -> str:
    return (
        value.replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace('"', "&quot;")
        .replace("\n", "&#10;")
    )


def css(*parts: str | None) -> str:
    return ";".join(p for p in parts if p)


# ── Stencils (shapes draw.io does not have) ─────────────────────────────
def _port_stencil(arrow: str | None, dashed: bool = False) -> str:
    """A port usage: a small rounded square with its direction arrow inside (pdh-1/2/3, pdv-1/2/3).
    *dashed*: the dotted border of a reference port (port-l-2), the arrow stays solid."""
    paths = {
        "right": '<move x="3" y="7"/><line x="11" y="7"/><move x="8" y="4.5"/><line x="11" y="7"/><line x="8" y="9.5"/>',
        "left": '<move x="11" y="7"/><line x="3" y="7"/><move x="6" y="4.5"/><line x="3" y="7"/><line x="6" y="9.5"/>',
        "both": (
            '<move x="2.5" y="7"/><line x="11.5" y="7"/>'
            '<move x="5" y="4.8"/><line x="2.5" y="7"/><line x="5" y="9.2"/>'
            '<move x="9" y="4.8"/><line x="11.5" y="7"/><line x="9" y="9.2"/>'
        ),
        "down": '<move x="7" y="3"/><line x="7" y="11"/><move x="4.5" y="8"/><line x="7" y="11"/><line x="9.5" y="8"/>',
        "up": '<move x="7" y="11"/><line x="7" y="3"/><move x="4.5" y="6"/><line x="7" y="3"/><line x="9.5" y="6"/>',
        "vert": (
            '<move x="7" y="2.5"/><line x="7" y="11.5"/>'
            '<move x="4.8" y="5"/><line x="7" y="2.5"/><line x="9.2" y="5"/>'
            '<move x="4.8" y="9"/><line x="7" y="11.5"/><line x="9.2" y="9"/>'
        ),
        None: "",
    }[arrow]
    border = '<dashed dashed="1"/><dashpattern pattern="2 1.5"/><fillstroke/><dashed dashed="0"/>' if dashed else "<fillstroke/>"
    arrow_path = f"<path>{paths}</path><stroke/>" if paths else ""
    return stencil(
        f'<shape name="sysml2-port-{arrow}{"-ref" if dashed else ""}" w="14" h="14" aspect="fixed" strokewidth="inherit">'
        "<connections/>"
        '<background><roundrect x="0" y="0" w="14" h="14" arcsize="22"/></background>'
        f"<foreground>{border}{arrow_path}</foreground>"
        "</shape>"
    )


#: The arrow in a port or parameter: «in» points into its owner, «out» out of it (8.2.3, port-l/r/t/b).
SIDE_ARROW = {
    ("left", "in"): "right", ("left", "out"): "left", ("left", "inout"): "both",
    ("right", "in"): "left", ("right", "out"): "right", ("right", "inout"): "both",
    ("top", "in"): "down", ("top", "out"): "up", ("top", "inout"): "vert",
    ("bottom", "in"): "up", ("bottom", "out"): "down", ("bottom", "inout"): "vert",
}


ACCEPT_ICON = stencil(  # a flag notched on the left (accept-action-node)
    '<shape name="sysml2-accept" w="12" h="9" aspect="fixed" strokewidth="inherit"><connections/>'
    '<background><path><move x="0" y="0"/><line x="12" y="0"/><line x="12" y="9"/>'
    '<line x="0" y="9"/><line x="3.5" y="4.5"/><close/></path></background>'
    "<foreground><fill/></foreground></shape>"
)
SEND_ICON = stencil(  # a pentagon pointing right (send-action-node)
    '<shape name="sysml2-send" w="12" h="9" aspect="fixed" strokewidth="inherit"><connections/>'
    '<background><path><move x="0" y="0"/><line x="8" y="0"/><line x="12" y="4.5"/>'
    '<line x="8" y="9"/><line x="0" y="9"/><close/></path></background>'
    "<foreground><fill/></foreground></shape>"
)
# The marks SysML v2 adds behind the open triangle; draw.io has no arrow head for them.
TYPING_MARK = stencil(  # «defined by»: two dots across the line
    '<shape name="sysml2-typing" w="4" h="12" aspect="fixed"><connections/><background/>'
    '<foreground><ellipse x="0" y="0" w="4" h="4"/><fill/><ellipse x="0" y="8" w="4" h="4"/><fill/></foreground></shape>'
)
REF_SUBSET_MARK = stencil(  # reference subsetting: four dots
    '<shape name="sysml2-refsubset" w="10" h="12" aspect="fixed"><connections/><background/>'
    '<foreground><ellipse x="0" y="0" w="4" h="4"/><fill/><ellipse x="0" y="8" w="4" h="4"/><fill/>'
    '<ellipse x="6" y="0" w="4" h="4"/><fill/><ellipse x="6" y="8" w="4" h="4"/><fill/></foreground></shape>'
)
REDEFINITION_MARK = stencil(  # redefinition: a bar across the line
    '<shape name="sysml2-redefinition" w="2" h="14" aspect="fixed"><connections/><background/>'
    '<foreground><rect x="0" y="0" w="1.6" h="14"/><fill/></foreground></shape>'
)


# ── Styles ──────────────────────────────────────────────────────────────
def box_style(*, usage: bool, ref: bool = False, container: bool = False) -> str:
    """Definition: square corners. Usage: rounded. Reference usage: rounded and dashed (8.2.3)."""
    return css(
        "rounded=1;absoluteArcSize=1;arcSize=16" if usage else "rounded=0",
        TEXT,
        "verticalAlign=top;overflow=fill;spacing=0",
        f"fillColor={PAPER}",
        LINE,
        "strokeWidth=1.2" if usage else "strokeWidth=1.4",
        "dashed=1" if ref else None,
        "container=1;collapsible=0;recursiveResize=0" if container else None,
    )


PACKAGE_TAB = css(
    "shape=folder;tabPosition=left;tabWidth=90;tabHeight=24",
    "container=1;collapsible=0;recursiveResize=0",
    TEXT,
    "align=left;verticalAlign=top;spacingLeft=6;spacingTop=4",
    "fontStyle=1",
    f"fillColor={PAPER}",
    LINE,
    "strokeWidth=1.2",
)
PACKAGE_INSIDE = css(
    "shape=folder;tabPosition=left;tabWidth=60;tabHeight=12",
    "container=1;collapsible=0;recursiveResize=0",
    TEXT,
    "align=center;verticalAlign=top;spacingTop=18",
    "fontStyle=1",
    f"fillColor={PAPER}",
    LINE,
    "strokeWidth=1.2",
)
NOTE = css("shape=note;size=12", TEXT, "align=left;verticalAlign=top;spacingLeft=6;spacingTop=2", f"fillColor={PAPER}", LINE)
# A note with a centred keyword header over left-aligned text (doc, comment, metadata, rep). overflow=width makes the
# label as wide as the box, so the header centres on the box (also after a resize), not on the longest text line;
# it drops the cell's spacing, so the label carries its own margin.
NOTE_HEAD = css("shape=note;size=12", TEXT, "align=left;verticalAlign=top;overflow=width", f"fillColor={PAPER}", LINE)


def note_head(head: str, body: str) -> str:
    return f'<div style="padding:4px 8px 0 8px"><div style="text-align:center">{head}</div>{body}</div>'
#: draw.io's rectangle with a style per corner; the corner size stays fixed (in px) when the shape is resized.
CORNER_RECT = "shape=mxgraph.basic.rect;rectStyle=square;absoluteCornerSize=1;indent=0"
#: framed-view: square top-left corner, the other three rounded; «view» and the name sit in the tab.
FRAME = css(
    CORNER_RECT,
    "size=8;topLeftStyle=square;topRightStyle=rounded;bottomRightStyle=rounded;bottomLeftStyle=rounded",
    "container=1;collapsible=0;recursiveResize=0",
    TEXT,
    "whiteSpace=nowrap;align=left;verticalAlign=top;spacingLeft=6;spacingTop=2",
    f"fillColor={PAPER}",
    LINE,
    "strokeWidth=1.2",
)
#: view-frame-name-compartment: the tab's outline (bottom and right side, bottom-right corner rounded), drawn over the
#: frame's own label. pointerEvents=0: a click on the name selects the frame and a double-click edits it; the tab's
#: border still selects the tab, to make it wider for a long name.
FRAME_TAB = css(CORNER_RECT, "size=6;top=0;left=0;bottomRightStyle=rounded", "fillColor=none", LINE, "strokeWidth=1.2",
                "editable=0;movable=0;rotatable=0;deletable=0;connectable=0;pointerEvents=0")
#: view-frame-info-compartment-bl/br: rounded on the inner corner and on the frame's corner it sits in.
INFO_CORNERS = {"bl": "topRightStyle=rounded;bottomLeftStyle=rounded",
                "br": "topLeftStyle=rounded;bottomRightStyle=rounded"}


def view_frame(cid: str, name: str, x: float, y: float, w: float, h: float, *, tab_w: int = 110,
               info: dict[str, tuple[str, int]] | None = None) -> list[str]:
    """framed-view: the frame, its name tab and the info compartments (corner -> (text, width)), which stay in their
    corners when the frame is resized."""
    cells = [vertex(cid, name, FRAME, x, y, w, h, kind="view", metaclass="ViewUsage"),
             vertex(f"{cid}t", "", FRAME_TAB, 0, 0, tab_w, 22, parent=cid)]
    for corner, (text, iw) in (info or {}).items():
        style = css(CORNER_RECT, "size=8", INFO_CORNERS[corner], TEXT, "fontSize=9;align=left;spacingLeft=4",
                    f"fillColor={PAPER}", LINE)
        rx, ox = (0, 0) if corner == "bl" else (1, -iw)
        cells.append(vertex(f"{cid}{corner}", text, style, rx, 1, iw, 24, parent=cid, relative=True, offset=(ox, -24)))
    return cells
PORT_LABEL = css(
    f"fontColor={INK};fontSize=9;html=1",
    "resizable=0;rotatable=0",
    f"fillColor={PAPER}",
    LINE,
    "strokeWidth=1.1",
    "labelPosition=left;align=right;verticalLabelPosition=top;verticalAlign=bottom;spacingRight=2",
)
PORT_PLAIN = css("rounded=1;arcSize=22", PORT_LABEL)
PORT_BASE = css(f"fontColor={INK};fontSize=9;html=1", "resizable=0;rotatable=0", f"fillColor={PAPER}", LINE, "strokeWidth=1.1")
PORT_LABEL_AT = {
    "left": "labelPosition=left;align=right;verticalLabelPosition=top;verticalAlign=bottom;spacingRight=2",
    "right": "labelPosition=right;align=left;verticalLabelPosition=top;verticalAlign=bottom;spacingLeft=2",
    "top": "labelPosition=left;align=right;verticalLabelPosition=top;verticalAlign=bottom;spacingRight=2",
    "bottom": "labelPosition=right;align=left;verticalLabelPosition=bottom;verticalAlign=top;spacingLeft=2",
}
#: Parameters sit outside their action's border (param-l/r/t/b-1); on top and bottom the label is on the other side.
PARAM_LABEL_AT = {
    **PORT_LABEL_AT,
    "top": "labelPosition=right;align=left;verticalLabelPosition=top;verticalAlign=bottom;spacingLeft=2",
    "bottom": "labelPosition=left;align=right;verticalLabelPosition=bottom;verticalAlign=top;spacingRight=2",
}


def port_style(side: str, direction: str | None, dashed: bool = False, *, param: bool = False) -> str:
    arrow = SIDE_ARROW[(side, direction)] if direction else None
    return css(_port_stencil(arrow, dashed), PORT_BASE, (PARAM_LABEL_AT if param else PORT_LABEL_AT)[side])
START = css("ellipse;shape=startState;html=1;aspect=fixed", f"fillColor={INK};strokeColor={INK}")
DONE = css("ellipse;shape=endState;html=1;aspect=fixed", f"fillColor={INK};strokeColor={INK}")
TERMINATE = css("shape=sumEllipse;perimeter=ellipsePerimeter;html=1;aspect=fixed", f"fillColor={PAPER};strokeColor={INK};strokeWidth=1.2")
BAR = css("rounded=0;html=1", f"fillColor={INK};strokeColor={INK}")
DIAMOND = css("rhombus;html=1", f"fillColor={PAPER};strokeColor={INK};strokeWidth=1.2")
ACTOR = css(
    "shape=umlActor;verticalLabelPosition=bottom;verticalAlign=top;outlineConnect=0",
    TEXT,
    f"fillColor={PAPER}",
    LINE,
    "strokeWidth=1.2;fontStyle=1",
)
ICON = "editable=0;movable=0;resizable=0;rotatable=0;deletable=0;connectable=0;" f"fillColor={INK};strokeColor=none"
MARK = "editable=0;movable=0;resizable=0;rotatable=0;deletable=0;connectable=0;" f"fillColor={INK};strokeColor=none"
#: n-ary connection dot, proxy (a usage of a nested feature on the border): a black dot, its label outside.
BLACK_DOT = css("ellipse;html=1;aspect=fixed;resizable=0", f"fillColor={INK};strokeColor={INK}", f"fontColor={INK};fontSize=9")
DOT_LABEL_LEFT = "labelPosition=left;align=right;verticalLabelPosition=middle;verticalAlign=middle;spacingRight=3"  # cdot-label
DOT_LABEL_ABOVE = "labelPosition=center;align=center;verticalLabelPosition=top;verticalAlign=bottom"  # (rel-name)?
DOT_LABEL_RIGHT = "labelPosition=right;align=left;verticalLabelPosition=middle;verticalAlign=middle;spacingLeft=3"  # proxy-label
#: entry-action-1: the state machine's entry (its first transition starts here), a small black rounded box.
ENTRY_BLACK = css("rounded=1;arcSize=30;html=1", f"fillColor={INK};strokeColor={INK}")
SWIMLANE = css("rounded=0", TEXT, "verticalAlign=top;spacingTop=4;fontStyle=1", "fillColor=none", f"strokeColor={INK}",
               "dashed=1;dashPattern=2 2;container=1;collapsible=0;recursiveResize=0")
PACKAGE_IMPORTED = PACKAGE_TAB + ";dashed=1;dashPattern=8 4"
LIFELINE = css(
    "shape=umlLifeline;perimeter=lifelinePerimeter;size=46",
    "container=1;dropTarget=0;collapsible=0;recursiveResize=0;outlineConnect=0;portConstraint=eastwest",
    "rounded=1;absoluteArcSize=1;arcSize=16",
    TEXT,
    "verticalAlign=top;spacingTop=4",
    f"fillColor={PAPER}",
    LINE,
    "strokeWidth=1.2",
)
EVENT_X = stencil(  # sq-ev-occurrence-label: a bold cross on the lifeline
    '<shape name="sysml2-event" w="12" h="10" aspect="fixed"><connections/><background/>'
    '<foreground><strokewidth width="3"/><path><move x="1" y="1"/><line x="11" y="9"/><move x="1" y="9"/><line x="11" y="1"/></path><stroke/></foreground></shape>'
)


def _on_line_marker(head: str) -> str:
    """flow-node / message-node: a short arrow placed ON a connection, its «flow»/«message» label above."""
    tip = (
        '<path><move x="15" y="0.5"/><line x="27" y="5"/><line x="15" y="9.5"/><close/></path><fillstroke/>'
        if head == "filled"
        else f'<fillcolor color="{PAPER}"/><path><move x="15" y="0.5"/><line x="27" y="5"/><line x="15" y="9.5"/>'
             '<line x="18" y="5"/><close/></path><fillstroke/>'
    )
    return stencil(
        f'<shape name="sysml2-on-line-{head}" w="40" h="10" aspect="variable" strokewidth="inherit"><connections/><background/>'
        f'<foreground><path><move x="0" y="5"/><line x="40" y="5"/></path><stroke/>{tip}</foreground></shape>'
    )


ON_LINE = css(f"fillColor={INK};strokeColor={INK}", f"fontColor={INK};fontSize=9;html=1",
              "verticalLabelPosition=top;verticalAlign=bottom;labelPosition=center;align=center")


def edge_style(ends: str, *, dashed: str | None = None) -> str:
    return css(
        "edgeStyle=orthogonalEdgeStyle;rounded=0;orthogonalLoop=1;jettySize=auto;html=1",
        ends,
        f"strokeColor={INK};strokeWidth=1.2",
        f"dashed=1;dashPattern={dashed}" if dashed else None,
        f"fontColor={INK};fontSize=10;labelBackgroundColor={PAPER}",
        "verticalAlign=bottom",  # 8.2.3 writes a line's label above it
    )


NO_HEADS = "startArrow=none;endArrow=none"
OPEN = "startArrow=none;endArrow=open;endFill=0;endSize=10"
TRIANGLE = "startArrow=none;endArrow=block;endFill=0;endSize=12"
FILLED = "startArrow=none;endArrow=block;endFill=1;endSize=8"
#: message: a closed hollow dart with a notch (message.svg); the open V stays for event lines.
MESSAGE = "startArrow=none;endArrow=classic;endFill=0;endSize=10"
DASH = "6 4"
DOT = "2 3"


# ── Labels (8.2.3: «keyword» over the name, compartments under a line) ──
#: Compartment titles 8.2.3 writes upright (the control actions'); every other title is italic.
UPRIGHT_TITLES = {"if condition", "then body", "else body", "while condition", "until condition", "for iterator", "loop body"}


def keyword_label(keyword: str | None, name: str, compartments: list[tuple[str, list[str]]] | None = None) -> str:
    head = f"«{keyword}»<br>" if keyword else ""
    out = f'<div style="text-align:center;padding:4px 4px 3px 4px;">{head}<b>{name}</b></div>'
    for title, rows in compartments or []:
        body = "<br>".join(rows)
        shown = title if title in UPRIGHT_TITLES else f"<i>{title}</i>"
        heading = f'<div style="text-align:center;">{shown}</div>' if title else ""
        out += f'<div style="border-top:1px solid {INK};padding:1px 6px 3px 6px;text-align:left;">{heading}{body}</div>'
    return out


# ── Model of a library entry ────────────────────────────────────────────
@dataclass
class Entry:
    title: str
    cells: list[str]  # mxCell / object XML, ids unique within the entry
    w: int
    h: int
    edge: bool = False
    note: str = ""  # caption under the shape in the overview, if not the title


@dataclass
class Palette:
    file: str
    name: str
    entries: list[Entry] = field(default_factory=list)


def data_attrs(kind: str | None, metaclass: str | None) -> str:
    out = ""
    if kind:
        out += f' kind="{attr(kind)}"'
    if metaclass:
        out += f' metaclass="{attr(metaclass)}"'
    return out + f' library="{attr(CREDIT)}"'


def vertex(cid: str, label: str, style: str, x: float, y: float, w: float, h: float, *,
           parent: str = "1", kind: str | None = None, metaclass: str | None = None,
           relative: bool = False, offset: tuple[float, float] | None = None) -> str:
    rel = ' relative="1"' if relative else ""
    off = f'<mxPoint x="{offset[0]}" y="{offset[1]}" as="offset"/>' if offset else ""
    geo = f'<mxGeometry x="{x}" y="{y}" width="{w}" height="{h}"{rel} as="geometry">{off}</mxGeometry>'
    if kind or metaclass:
        return (
            f'<object label="{attr(label)}"{data_attrs(kind, metaclass)} id="{cid}">'
            f'<mxCell style="{attr(style)}" vertex="1" parent="{parent}">{geo}</mxCell></object>'
        )
    connectable = ' connectable="0"' if "connectable=0" in style else ""
    return f'<mxCell id="{cid}" value="{attr(label)}" style="{attr(style)}" vertex="1"{connectable} parent="{parent}">{geo}</mxCell>'


def edge(cid: str, label: str, style: str, x1: float, y1: float, x2: float, y2: float, *,
         kind: str, metaclass: str | None, parent: str = "1") -> str:
    geo = (
        '<mxGeometry relative="1" as="geometry">'
        f'<mxPoint x="{x1}" y="{y1}" as="sourcePoint"/><mxPoint x="{x2}" y="{y2}" as="targetPoint"/></mxGeometry>'
    )
    return (
        f'<object label="{attr(label)}"{data_attrs(kind, metaclass)} id="{cid}">'
        f'<mxCell style="{attr(style)}" edge="1" parent="{parent}">{geo}</mxCell></object>'
    )


# ── Builders ────────────────────────────────────────────────────────────
def box(title: str, keyword: str | None, name: str, *, usage: bool, kind: str, metaclass: str,
        w: int = 160, h: int = 60, ref: bool = False, container: bool = False,
        compartments: list[tuple[str, list[str]]] | None = None, icon: str | None = None) -> Entry:
    cells = [vertex("2", keyword_label(keyword, name, compartments),
                    box_style(usage=usage, ref=ref, container=container), 0, 0, w, h, kind=kind, metaclass=metaclass)]
    if icon:  # accept/send: the small black mark top-left, fixed to its box
        cells.append(vertex("3", "", f"{icon};{ICON}", 8, 7, 12, 9, parent="2"))
    return Entry(title, cells, w, h)


def port_entry(title: str, side: str, direction: str | None, name: str, *, dashed: bool = False,
               kind: str = "port", metaclass: str = "PortUsage") -> Entry:
    style = port_style(side, direction, dashed, param=kind == "parameter")
    return Entry(title, [vertex("2", name, style, 0, 0, 14, 14, kind=kind, metaclass=metaclass)], 14, 14)


PORT_NAMES = {"in": "fuelIn : FuelPort", "out": "torqueOut : TorquePort", "inout": "data : BusPort"}


def all_ports() -> list[Entry]:
    """A port for every border and direction, so nobody has to flip one (D2)."""
    out = [port_entry("port (no direction)", "left", None, "p : P")]
    for side in ("left", "right", "top", "bottom"):
        for d in ("in", "out", "inout"):
            out.append(port_entry(f"port · {side} border · {d}", side, d, PORT_NAMES[d]))
    out.append(port_entry("port (reference, on a nested part) · dotted", "left", "in", "fuelIn : FuelPort", dashed=True))
    for side, d in (("right", "out"), ("top", "in"), ("bottom", "out")):
        out.append(port_entry(f"port (reference) · {side} border · dotted", side, d, PORT_NAMES[d], dashed=True))
    out.append(port_entry("port, conjugated (~)", "left", "in", "fuelIn : ~FuelPort"))
    out.append(Entry("port (large, name inside)", [vertex(
        "2", "fuelIn : FuelPort", css("rounded=1;arcSize=30", TEXT, "horizontal=0;fontSize=9", f"fillColor={PAPER}", LINE,
                                  "strokeWidth=1.1"), 0, 0, 20, 80, kind="port", metaclass="PortUsage")], 20, 80))
    return out


def simple(title: str, label: str, style: str, w: int, h: int, *, kind: str, metaclass: str) -> Entry:
    return Entry(title, [vertex("2", label, style, 0, 0, w, h, kind=kind, metaclass=metaclass)], w, h)


def end_label(cid: str, text: str, parent: str, at: float, *, above: bool = True) -> str:
    """A text riding on a line near one end (x: -1 = source, 1 = target): a rolename, a multiplicity."""
    style = css("edgeLabel;html=1;resizable=0;points=[]", f"fontColor={INK};fontSize=9", "labelBackgroundColor=none",
                "align=center;verticalAlign=middle")
    return (f'<mxCell id="{cid}" value="{attr(text)}" style="{attr(style)}" vertex="1" connectable="0" parent="{parent}">'
            f'<mxGeometry x="{at}" relative="1" as="geometry"><mxPoint x="0" y="{-9 if above else 9}" as="offset"/></mxGeometry></mxCell>')


def line(title: str, label: str, ends: str, *, kind: str, metaclass: str | None, dashed: str | None = None,
         mark: str | None = None, mark_size: tuple[int, int] = (0, 0),
         end_texts: tuple[tuple[str, str], tuple[str, str]] | None = None) -> Entry:
    """A relationship, drawn left (source) to right (target), 160 wide."""
    cells = [edge("2", label, edge_style(ends, dashed=dashed), 0, 20, 160, 20, kind=kind, metaclass=metaclass)]
    if end_texts:
        (r1, m1), (r2, m2) = end_texts  # connection-def-graphical: rolename above the line, multiplicity below
        cells += [end_label("4", r1, "2", -0.7), end_label("5", m1, "2", -0.7, above=False),
                  end_label("6", r2, "2", 0.7), end_label("7", m2, "2", 0.7, above=False)]
    if mark:
        # The mark rides on the line just behind the triangle (x: -1 = source, 1 = target).
        mw, mh = mark_size
        cells.append(vertex("3", "", f"{mark};{MARK}", 0.79, 0, mw, mh, parent="2", relative=True,
                            offset=(-mw / 2, -mh / 2)))
    return Entry(title, cells, 160, 40, edge=True)


def part_with_ports() -> Entry:
    """A worked example: a part with an in port left and an out port right, ports as children on its border."""
    w, h = 160, 70
    cells = [
        vertex("2", keyword_label("part", "engine : Engine"), box_style(usage=True, container=True), 7, 0, w, h,
               kind="part", metaclass="PartUsage"),
        vertex("3", "fuelIn : FuelPort", port_style("left", "in"), 0, 0.5, 14, 14, parent="2",
               relative=True, offset=(-7, -7), kind="port", metaclass="PortUsage"),
        vertex("4", "torqueOut : TorquePort", port_style("right", "out"), 1, 0.5, 14, 14, parent="2", relative=True,
               offset=(-7, -7), kind="port", metaclass="PortUsage"),
    ]
    return Entry("part with ports (example)", cells, w + 14, h)


def action_with_params() -> Entry:
    """A worked example: an action with an in parameter left and an out parameter right, both just outside its border."""
    w, h = 160, 70
    cells = [
        vertex("2", keyword_label("action", "generateTorque"), box_style(usage=True, container=True), 14, 0, w, h,
               kind="action", metaclass="ActionUsage"),
        vertex("3", "fuel : Fuel", port_style("left", "in", param=True), 0, 0.5, 14, 14, parent="2",
               relative=True, offset=(-14, -7), kind="parameter", metaclass="ReferenceUsage"),
        vertex("4", "torque : Torque", port_style("right", "out", param=True), 1, 0.5, 14, 14, parent="2",
               relative=True, offset=(0, -7), kind="parameter", metaclass="ReferenceUsage"),
    ]
    return Entry("action with parameters (example)", cells, w + 28, h)


# ── The palettes ────────────────────────────────────────────────────────
ATTRS = ("attributes", ["mass : MassValue", "maxSpeed : SpeedValue"])
PARTS = ("parts", ["engine : Engine", "wheels : Wheel [4]"])
PORTS = ("ports", ["fuelIn : FuelPort"])


def structure() -> Palette:
    p = Palette("SysML-v2-1-Structure.xml", "SysML v2 · Structure")
    p.entries += [
        simple("package (name in tab)", "PackageName", PACKAGE_TAB, 200, 120, kind="package", metaclass="Package"),
        simple("package (name inside)", "PackageName", PACKAGE_INSIDE, 200, 120, kind="package", metaclass="Package"),
        box("part def", "part def", "Vehicle", usage=False, kind="part_def", metaclass="PartDefinition", container=True),
        box("part def with compartments", "part def", "Vehicle", usage=False, kind="part_def", metaclass="PartDefinition",
            w=180, h=175, container=True, compartments=[ATTRS, PARTS, PORTS]),
        box("part", "part", "vehicle : Vehicle", usage=True, kind="part", metaclass="PartUsage", container=True),
        box("part with compartments", "part", "vehicle : Vehicle", usage=True, kind="part", metaclass="PartUsage",
            w=180, h=135, container=True, compartments=[ATTRS, PARTS]),
        box("part (reference)", "ref part", "driver : Person", usage=True, ref=True, kind="part", metaclass="PartUsage",
            container=True),
        box("attribute def", "attribute def", "MassValue", usage=False, kind="attribute_def", metaclass="AttributeDefinition"),
        box("attribute", "attribute", "mass : MassValue", usage=True, kind="attribute", metaclass="AttributeUsage"),
        box("port def", "port def", "FuelPort", usage=False, kind="port_def", metaclass="PortDefinition",
            w=160, h=80, compartments=[("directed features", ["in fuel : Fuel"])]),
        *all_ports(),
        part_with_ports(),
        box("item def", "item def", "Fuel", usage=False, kind="item_def", metaclass="ItemDefinition"),
        box("item", "item", "fuel : Fuel", usage=True, kind="item", metaclass="ItemUsage"),
        box("interface def", "interface def", "FuelInterface", usage=False, kind="interface_def",
            metaclass="InterfaceDefinition", w=160, h=80, compartments=[("ends", ["supplier : FuelPort", "consumer : ~FuelPort"])]),
        box("connection def", "connection def", "FuelLine", usage=False, kind="connection_def", metaclass="ConnectionDefinition"),
        box("enum def", "enum def", "Colour", usage=False, kind="enum_def", metaclass="EnumerationDefinition",
            w=160, h=105, compartments=[("enums", ["red", "green", "blue"])]),
        simple("comment", "Text of the comment.", NOTE, 160, 60, kind="comment", metaclass="Comment"),
        simple("documentation", note_head("«doc»", "Text of the documentation."), NOTE_HEAD, 160, 60, kind="doc", metaclass="Documentation"),
        simple("comment with keyword", note_head("«comment»<br>note1", "Text of the comment."), NOTE_HEAD, 160, 60, kind="comment",
               metaclass="Comment"),
        simple("package (imported)", "PackageName", PACKAGE_IMPORTED, 200, 120, kind="package", metaclass="Package"),
        simple("package (imported, name inside)", "PackageName", PACKAGE_INSIDE + ";dashed=1;dashPattern=8 4", 200, 120,
               kind="package", metaclass="Package"),
        box("variation part def", "variation part def", "Engine", usage=False, kind="part_def", metaclass="PartDefinition",
            w=180, h=90, container=True, compartments=[("variants", ["variant petrol : PetrolEngine;", "variant electric : EMotor;"])]),
        box("attribute (reference)", "attribute", "mass : MassValue", usage=True, ref=True, kind="attribute",
            metaclass="AttributeUsage"),
        box("port (as a box)", "port", "fuelIn : FuelPort", usage=True, kind="port", metaclass="PortUsage"),
        box("item (reference)", "ref item", "cargo : Cargo", usage=True, ref=True, kind="item", metaclass="ItemUsage"),
        box("interface (as a box)", "interface", "fuelLink : FuelInterface", usage=True, kind="interface", metaclass="InterfaceUsage"),
        box("connection (as a box)", "connection", "fuelLine : FuelLine", usage=True, kind="connection", metaclass="ConnectionUsage"),
        simple("n-ary connection dot", "hub", css(BLACK_DOT, DOT_LABEL_LEFT), 8, 8, kind="connection", metaclass="ConnectionUsage"),
        simple("proxy (feature on a border)", "engine.fuelIn", css(BLACK_DOT, DOT_LABEL_RIGHT), 10, 10, kind="proxy", metaclass="Feature"),
        box("enum (usage)", "enum", "colour : Colour", usage=True, kind="enum", metaclass="EnumerationUsage"),
        box("flow def", "flow def", "FuelFlow", usage=False, kind="flow_def", metaclass="FlowDefinition"),
        box("flow (as a box)", "flow", "fuelFlow : FuelFlow", usage=True, kind="flow", metaclass="FlowUsage"),
        box("allocation def", "allocation def", "LogicalToPhysical", usage=False, kind="allocation_def",
            metaclass="AllocationDefinition"),
        box("allocation (as a box)", "allocation", "a1 : LogicalToPhysical", usage=True, kind="allocation",
            metaclass="AllocationUsage"),
    ]
    return p


def behaviour() -> Palette:
    p = Palette("SysML-v2-2-Behaviour.xml", "SysML v2 · Behaviour")
    p.entries += [
        box("action def", "action def", "ProvidePower", usage=False, kind="action_def", metaclass="ActionDefinition",
            container=True),
        box("action", "action", "providePower", usage=True, kind="action", metaclass="ActionUsage", container=True),
        box("perform action", "perform action", "providePower", usage=True, kind="perform_action", metaclass="PerformActionUsage"),
        simple("start", "", START, 20, 20, kind="start", metaclass="ActionUsage"),
        simple("done", "", DONE, 22, 22, kind="done", metaclass="ActionUsage"),
        simple("terminate", "", TERMINATE, 20, 20, kind="terminate", metaclass="TerminateActionUsage"),
        simple("fork", "", BAR, 80, 6, kind="fork", metaclass="ForkNode"),
        simple("join", "", BAR, 80, 6, kind="join", metaclass="JoinNode"),
        simple("decide", "", DIAMOND, 30, 30, kind="decide", metaclass="DecisionNode"),
        simple("merge", "", DIAMOND, 30, 30, kind="merge", metaclass="MergeNode"),
        box("accept action", "accept action", "receive", usage=True, kind="accept", metaclass="AcceptActionUsage",
            w=160, h=70, compartments=[("", ["sig : Signal"])], icon=ACCEPT_ICON),
        box("send action", "send action", "notify", usage=True, kind="send", metaclass="SendActionUsage",
            w=160, h=70, compartments=[("", ["sig to target"])], icon=SEND_ICON),
        box("state def", "state def", "VehicleStates", usage=False, kind="state_def", metaclass="StateDefinition",
            container=True),
        box("state", "state", "operating", usage=True, kind="state", metaclass="StateUsage", container=True),
        box("state with actions", "state", "operating", usage=True, kind="state", metaclass="StateUsage", w=160, h=100,
            container=True, compartments=[("state actions", ["entry initialise;", "do monitor;", "exit shutDown;"])]),
        box("exhibit state", "exhibit state", "vehicleStates", usage=True, kind="exhibit_state", metaclass="ExhibitStateUsage"),
        line("succession", "", OPEN, kind="succession", metaclass="SuccessionAsUsage", dashed=DASH),
        line("succession with guard", "[guard]", OPEN, kind="succession", metaclass="TransitionUsage", dashed=DASH),
        line("flow", "«flow»<br>fuel", FILLED, kind="flow", metaclass="FlowUsage"),
        line("succession flow", "«succession flow»", FILLED, kind="succession_flow", metaclass="SuccessionFlowUsage", dashed=DOT),
        line("transition", "trigger [guard] / effect", OPEN, kind="transition", metaclass="TransitionUsage"),
        box("action (reference)", "ref action", "providePower", usage=True, ref=True, kind="action",
            metaclass="ActionUsage", container=True),
        port_entry("parameter · left border · in", "left", "in", "fuel : Fuel", kind="parameter", metaclass="ReferenceUsage"),
        port_entry("parameter · right border · out", "right", "out", "torque : Torque", kind="parameter",
                   metaclass="ReferenceUsage"),
        port_entry("parameter · top border · in", "top", "in", "cmd : Command", kind="parameter", metaclass="ReferenceUsage"),
        port_entry("parameter · bottom border · out", "bottom", "out", "status : Status", kind="parameter",
                   metaclass="ReferenceUsage"),
        port_entry("parameter · left border · inout", "left", "inout", "x : X", kind="parameter", metaclass="ReferenceUsage"),
        action_with_params(),
        box("assign action", "assign", "", usage=True, kind="assign", metaclass="AssignmentActionUsage", w=160, h=64,
            compartments=[("", ["count := count + 1"])]),
        box("if action", "if", "", usage=True, kind="if_action", metaclass="IfActionUsage", w=170, h=150,
            compartments=[("if condition", ["fuel &gt; 0"]), ("then body", ["{ action drive; }"]), ("else body", ["{ action refuel; }"])]),
        box("while loop", "loop", "", usage=True, kind="while_loop", metaclass="WhileLoopActionUsage", w=170, h=150,
            compartments=[("while condition", ["not done"]), ("loop body", ["{ action step; }"]), ("until condition", ["timeOut"])]),
        box("for loop", "loop", "", usage=True, kind="for_loop", metaclass="ForLoopActionUsage", w=170, h=110,
            compartments=[("for iterator", ["i in 1..10"]), ("loop body", ["{ action step; }"])]),
        simple("swimlane", "driver", SWIMLANE, 140, 260, kind="swimlane", metaclass=None),
        box("calc def", "calc def", "Power", usage=False, kind="calc_def", metaclass="CalculationDefinition",
            w=170, h=130, compartments=[("parameters", ["in torque : TorqueValue", "in speed : SpeedValue"]),
                                        ("result", ["torque * speed"])]),
        box("calc", "calc", "power : Power", usage=True, kind="calc", metaclass="CalculationUsage"),
        box("state (reference)", "ref state", "operating", usage=True, ref=True, kind="state", metaclass="StateUsage",
            container=True),
        simple("entry (where the state machine starts)", "", ENTRY_BLACK, 24, 14, kind="entry", metaclass="ActionUsage"),
        box("entry action", "entry action", "initialise", usage=True, kind="entry_action", metaclass="ActionUsage"),
        box("do action", "do action", "monitor", usage=True, kind="do_action", metaclass="ActionUsage"),
        box("exit action", "exit action", "shutDown", usage=True, kind="exit_action", metaclass="ActionUsage"),
        line("transition from a decision", "[guard]", OPEN, kind="transition", metaclass="TransitionUsage"),
        line("else branch", "else", OPEN, kind="succession", metaclass="TransitionUsage", dashed=DASH),
        line("succession between states", "", OPEN, kind="succession", metaclass="SuccessionAsUsage"),
        line("succession between states (dashed)", "", OPEN, kind="succession", metaclass="SuccessionAsUsage", dashed=DASH),
        line("binding (action parameters)", "=", NO_HEADS, kind="binding", metaclass="BindingConnectorAsUsage"),
        on_connection("flow on a connection", "«flow» fuel", "filled", "flow"),
    ]
    return p


def requirements() -> Palette:
    p = Palette("SysML-v2-3-Requirements.xml", "SysML v2 · Requirements and use cases")
    doc = ("doc", ["The vehicle mass shall be<br>less than 2000 kg."])
    p.entries += [
        box("requirement def", "requirement def", "MassRequirement", usage=False, kind="requirement_def",
            metaclass="RequirementDefinition"),
        box("requirement def with doc", "requirement def", "MassRequirement", usage=False, kind="requirement_def",
            metaclass="RequirementDefinition", w=230, h=150,
            compartments=[doc, ("attributes", ["massActual : MassValue"]),
                          ("require constraints", ["constraint { massActual &lt; 2000 [kg] }"])]),
        box("requirement", "requirement", "vehicleMass : MassRequirement", usage=True, kind="requirement",
            metaclass="RequirementUsage", w=180, h=80, compartments=[doc]),
        box("constraint def", "constraint def", "MassLimit", usage=False, kind="constraint_def", metaclass="ConstraintDefinition"),
        box("constraint", "constraint", "massLimit : MassLimit", usage=True, kind="constraint", metaclass="ConstraintUsage"),
        box("constraint (reference)", "ref constraint", "massLimit", usage=True, ref=True, kind="constraint",
            metaclass="ConstraintUsage"),
        box("use case def", "use case def", "TransportPassenger", usage=False, kind="use_case_def",
            metaclass="UseCaseDefinition", container=True),
        box("use case", "use case", "transportPassenger", usage=True, kind="use_case", metaclass="UseCaseUsage",
            container=True),
        simple("actor", "driver", ACTOR, 30, 60, kind="actor", metaclass="PartUsage"),
        box("subject", "subject", "vehicle : Vehicle", usage=True, kind="subject", metaclass="ReferenceUsage"),
        box("verification def", "verification def", "MassTest", usage=False, kind="verification_def",
            metaclass="VerificationCaseDefinition"),
        box("verification", "verification", "massTest : MassTest", usage=True, kind="verification",
            metaclass="VerificationCaseUsage"),
        line("satisfy", "«satisfy»", OPEN, kind="satisfy", metaclass="SatisfyRequirementUsage"),
        line("verify", "«verify»", OPEN, kind="verify", metaclass="RequirementVerificationMembership"),
        line("include use case", "«include»", OPEN, kind="include", metaclass="IncludeUseCaseUsage"),
        line("actor or subject link", "", NO_HEADS, kind="connect", metaclass=None),
        box("requirement (reference)", "ref requirement", "vehicleMass", usage=True, ref=True, kind="requirement",
            metaclass="RequirementUsage"),
        box("satisfy requirement (as a box)", "satisfy requirement", "vehicleMass", usage=True, kind="satisfy",
            metaclass="SatisfyRequirementUsage"),
        box("concern def", "concern def", "Safety", usage=False, kind="concern_def", metaclass="ConcernDefinition"),
        box("concern", "concern", "safety : Safety", usage=True, kind="concern", metaclass="ConcernUsage"),
        box("stakeholder", "stakeholder", "operator : Person", usage=True, kind="stakeholder", metaclass="PartUsage"),
        box("frame concern", "frame concern", "safety", usage=True, kind="frame_concern", metaclass="ConcernUsage"),
        box("assume constraint", "assume constraint", "massKnown", usage=True, kind="assume_constraint",
            metaclass="ConstraintUsage"),
        box("require constraint", "require constraint", "massLimit", usage=True, kind="require_constraint",
            metaclass="ConstraintUsage"),
        box("assert constraint", "assert constraint", "massLimit", usage=True, kind="assert_constraint",
            metaclass="AssertConstraintUsage"),
        box("verify requirement", "verify requirement", "vehicleMass", usage=True, kind="verify_requirement",
            metaclass="RequirementUsage"),
        box("analysis def", "analysis def", "FuelEconomy", usage=False, kind="analysis_def",
            metaclass="AnalysisCaseDefinition", w=200, h=110,
            compartments=[("objective", ["lowConsumption {", "&nbsp;&nbsp;doc /* Minimise fuel use. */", "}"])]),
        box("analysis", "analysis", "fuelEconomy : FuelEconomy", usage=True, kind="analysis", metaclass="AnalysisCaseUsage"),
        box("include use case (as a box)", "include use case", "refuel", usage=True, kind="include",
            metaclass="IncludeUseCaseUsage"),
        box("actor (as a box)", "actor", "driver : Person", usage=True, kind="actor", metaclass="PartUsage"),
        line("frame", "«frame»", OPEN, kind="frame", metaclass="FramedConcernMembership"),
        line("assume", "«assume»", OPEN, kind="assume", metaclass="RequirementConstraintMembership"),
        line("require", "«require»", OPEN, kind="require", metaclass="RequirementConstraintMembership"),
        line("assert", "«assert»", OPEN, kind="assert", metaclass="AssertConstraintUsage"),
        line("concern–stakeholder link", "", NO_HEADS, kind="stakeholder_link", metaclass="StakeholderMembership"),
    ]
    return p


def relationships() -> Palette:
    p = Palette("SysML-v2-4-Relationships.xml", "SysML v2 · Relationships")
    p.entries += [
        line("subclassification (specializes)", "", TRIANGLE, kind="specialization", metaclass="Subclassification"),
        line("defined by (feature typing) ≈", "", TRIANGLE, kind="typing", metaclass="FeatureTyping",
             mark=TYPING_MARK, mark_size=(4, 12)),
        line("subsetting", "", TRIANGLE, kind="subsetting", metaclass="Subsetting"),
        line("reference subsetting ≈", "", TRIANGLE, kind="reference_subsetting", metaclass="ReferenceSubsetting",
             mark=REF_SUBSET_MARK, mark_size=(10, 12)),
        line("redefinition ≈", "", TRIANGLE, kind="redefinition", metaclass="Redefinition",
             mark=REDEFINITION_MARK, mark_size=(2, 14)),
        line("composite membership (owner → part)", "", "startArrow=diamondThin;startFill=1;startSize=14;endArrow=none",
             kind="composition", metaclass="FeatureMembership"),
        line("reference membership (owner → ref)", "", "startArrow=diamondThin;startFill=0;startSize=14;endArrow=none",
             kind="reference", metaclass="FeatureMembership"),
        line("owned membership (namespace → member)", "", "startArrow=sysMLPackCont;startSize=12;endArrow=none",
             kind="membership", metaclass="OwningMembership"),
        line("import", "«import»", OPEN, kind="import", metaclass="MembershipImport", dashed="8 6"),
        line("dependency", "", OPEN, kind="dependency", metaclass="Dependency", dashed=DASH),
        line("connection", "", NO_HEADS, kind="connect", metaclass="ConnectionUsage"),
        line("interface", "«interface»", NO_HEADS, kind="interface", metaclass="InterfaceUsage"),
        line("binding", "=", NO_HEADS, kind="binding", metaclass="BindingConnectorAsUsage"),
        line("flow", "«flow»<br>fuel", FILLED, kind="flow", metaclass="FlowUsage"),
        line("allocate", "«allocate»", OPEN, kind="allocate", metaclass="AllocationUsage"),
        line("perform", "«perform»", OPEN, kind="perform", metaclass="PerformActionUsage"),
        line("exhibit", "«exhibit»", OPEN, kind="exhibit", metaclass="ExhibitStateUsage"),
        line("annotation (comment link)", "", NO_HEADS, kind="annotation", metaclass="Annotation", dashed=DASH),
        line("unowned membership (namespace → member)", "", "startArrow=oval;startFill=0;startSize=10;endArrow=none",
             kind="membership", metaclass="Membership"),
        line("import all members (::*)", "«import»*", OPEN, kind="import", metaclass="NamespaceImport", dashed="8 6"),
        line("import recursively (::**)", "«import»**", OPEN, kind="import", metaclass="MembershipImport", dashed="8 6"),
        simple("n-ary dependency dot", "", css(BLACK_DOT, DOT_LABEL_ABOVE), 8, 8, kind="dependency", metaclass="Dependency"),
        line("n-ary dependency · client link", "", NO_HEADS, kind="dependency_client", metaclass="Dependency", dashed=DASH),
        line("n-ary dependency · supplier link", "", OPEN, kind="dependency_supplier", metaclass="Dependency", dashed=DASH),
        line("connection def (as a line)", "FuelLine", NO_HEADS, kind="connection_def", metaclass="ConnectionDefinition",
             end_texts=(("supplier", "[1]"), ("consumer", "[1..*]"))),
        line("connection def (as a line, directed)", "FuelLine", OPEN, kind="connection_def",
             metaclass="ConnectionDefinition", end_texts=(("supplier", "[1]"), ("consumer", "[1..*]"))),
    ]
    return p


def occurrences() -> Palette:
    p = Palette("SysML-v2-5-Occurrences.xml", "SysML v2 · Occurrences and interactions")
    p.entries += [
        box("occurrence def", "occurrence def", "Trip", usage=False, kind="occurrence_def", metaclass="OccurrenceDefinition",
            container=True),
        box("occurrence", "occurrence", "trip : Trip", usage=True, kind="occurrence", metaclass="OccurrenceUsage",
            container=True),
        box("occurrence (reference)", "ref occurrence", "trip : Trip", usage=True, ref=True, kind="occurrence",
            metaclass="OccurrenceUsage", container=True),
        box("individual def", "individual def", "Vehicle_1", usage=False, kind="individual_def",
            metaclass="OccurrenceDefinition", container=True),
        box("snapshot", "snapshot", "parked", usage=True, kind="snapshot", metaclass="OccurrenceUsage"),
        box("timeslice", "timeslice", "driving", usage=True, kind="timeslice", metaclass="OccurrenceUsage"),
        box("event occurrence def", "event occurrence def", "Ignition", usage=False, kind="event_occurrence_def",
            metaclass="OccurrenceDefinition"),
        box("event occurrence", "event occurrence", "ignition : Ignition", usage=True, kind="event_occurrence",
            metaclass="EventOccurrenceUsage"),
        line("portion (occurrence ◖— snapshot/timeslice) ≈", "", "startArrow=oval;startFill=1;startSize=9;endArrow=none",
             kind="portion", metaclass="OccurrenceUsage"),
        simple("lifeline", keyword_label("part", "driver : Person"), LIFELINE, 140, 300, kind="part", metaclass="PartUsage"),
        simple("event on a lifeline", "ignition", css(EVENT_X, f"fillColor=none;strokeColor={INK}", f"fontColor={INK};fontSize=10;html=1",
               "labelPosition=right;align=left;verticalLabelPosition=middle;verticalAlign=middle;spacingLeft=4"), 12, 10,
               kind="event_occurrence", metaclass="EventOccurrenceUsage"),
        line("message", "«message»<br>ignite", MESSAGE, kind="message", metaclass="FlowUsage"),
        line("event (occurrence → event)", "«event»", OPEN, kind="event", metaclass="EventOccurrenceUsage"),
        line("succession (sequence)", "«succession»", OPEN, kind="succession", metaclass="SuccessionAsUsage", dashed=DASH),
        on_connection("message on a connection", "«message» ignite", "open", "message"),
    ]
    return p


def views() -> Palette:
    p = Palette("SysML-v2-6-Views.xml", "SysML v2 · Views and metadata")
    p.entries += [
        Entry("view frame", view_frame("2", "«view» ViewName", 0, 0, 210, 140), 210, 140),
        Entry("view frame with info compartments", view_frame(
            "2", "«view» ViewName", 0, 0, 290, 160,
            info={"bl": ("expose VehicleModel::**;", 140), "br": ("filter @Safety;", 130)}), 290, 160),
        box("view def", "view def", "StructureView", usage=False, kind="view_def", metaclass="ViewDefinition"),
        box("view", "view", "vehicleStructure : StructureView", usage=True, kind="view", metaclass="ViewUsage"),
        box("viewpoint def", "viewpoint def", "SafetyViewpoint", usage=False, kind="viewpoint_def",
            metaclass="ViewpointDefinition"),
        box("viewpoint", "viewpoint", "safety : SafetyViewpoint", usage=True, kind="viewpoint", metaclass="ViewpointUsage"),
        line("expose", "«expose»", OPEN, kind="expose", metaclass="MembershipExpose", dashed=DASH),
        line("expose all members (::*)", "«expose»*", OPEN, kind="expose", metaclass="NamespaceExpose", dashed=DASH),
        line("expose recursively (::**)", "«expose»**", OPEN, kind="expose", metaclass="MembershipExpose", dashed=DASH),
        box("metadata def", "metadata def", "Safety", usage=False, kind="metadata_def", metaclass="MetadataDefinition",
            w=160, h=80, compartments=[("attributes", ["isMandatory : Boolean"])]),
        simple("metadata (on an element)", note_head("«metadata»", "Safety<br>isMandatory = true"), NOTE_HEAD, 160, 60, kind="metadata",
               metaclass="MetadataUsage"),
        box("def with a user keyword (#)", "#Safety def", "Brake", usage=False, kind="extended_def", metaclass="Definition"),
        box("usage with a user keyword (#)", "#Safety", "brake : Brake", usage=True, kind="extended_usage", metaclass="Usage"),
        simple("textual representation", note_head("«rep»<br>r1", 'language = "sysml"<br>part def Vehicle;'), NOTE_HEAD, 180, 80,
               kind="rep", metaclass="TextualRepresentation"),
    ]
    return p


# ── Starter templates: small connected diagrams to start from ───────────
def link(cid: str, label: str, ends: str, src: str, tgt: str, *, kind: str, metaclass: str | None,
         dashed: str | None = None, parent: str = "1", at: str | None = None) -> str:
    """A line fastened to two shapes (it follows them when they move). *at*: exit/entry points."""
    style = css(edge_style(ends, dashed=dashed), at)
    return (
        f'<object label="{attr(label)}"{data_attrs(kind, metaclass)} id="{cid}">'
        f'<mxCell style="{attr(style)}" edge="1" parent="{parent}" source="{src}" target="{tgt}">'
        '<mxGeometry relative="1" as="geometry"/></mxCell></object>'
    )


def node(cid: str, keyword: str | None, name: str, x: float, y: float, w: float = 150, h: float = 50, *, usage: bool = True,
         kind: str, metaclass: str, parent: str = "1", container: bool = False, ref: bool = False,
         compartments: list[tuple[str, list[str]]] | None = None) -> str:
    return vertex(cid, keyword_label(keyword, name, compartments), box_style(usage=usage, ref=ref, container=container),
                  x, y, w, h, parent=parent, kind=kind, metaclass=metaclass)


EXIT_TOP, EXIT_BOTTOM, EXIT_RIGHT = ("exitX=0.5;exitY=0;exitDx=0;exitDy=0", "exitX=0.5;exitY=1;exitDx=0;exitDy=0",
                                    "exitX=1;exitY=0.5;exitDx=0;exitDy=0")
ENTRY_TOP, ENTRY_BOTTOM, ENTRY_LEFT = ("entryX=0.5;entryY=0;entryDx=0;entryDy=0", "entryX=0.5;entryY=1;entryDx=0;entryDy=0",
                                       "entryX=0;entryY=0.5;entryDx=0;entryDy=0")
DOWN = f"{EXIT_BOTTOM};{ENTRY_TOP}"
COMPOSITE = "startArrow=diamondThin;startFill=1;startSize=14;endArrow=none"


def t_decomposition() -> Entry:
    cells = [node("2", "part def", "Vehicle", 170, 0, usage=False, kind="part_def", metaclass="PartDefinition")]
    for i, (cid, name) in enumerate((("3", "engine : Engine"), ("4", "transmission : Transmission"), ("5", "wheels : Wheel [4]"))):
        cells.append(node(cid, "part", name, i * 175, 130, 160, kind="part", metaclass="PartUsage"))
        cells.append(link(f"1{cid}", "", COMPOSITE, "2", cid, kind="composition", metaclass="FeatureMembership", at=DOWN))
    return Entry("template · part decomposition", cells, 510, 180)


def on_line_marker(cid: str, label: str, parent: str, *, head: str = "filled", kind: str = "flow") -> str:
    """flow-node-r / message-node-r: the ▶ and its label, a child of the line, in its middle; it moves with the line.
    It does not turn with it: on a vertical line turn it in Arrange."""
    return vertex(cid, label, css(_on_line_marker(head), ON_LINE), 0, 0, 40, 10, parent=parent, relative=True,
                  offset=(-20, -5), kind=kind, metaclass="FlowUsage")


def flow_on_connection(cid: str, label: str, src: str, tgt: str, *, parent: str = "1") -> list[str]:
    """flow-on-connection: a plain line port to port, the flow's ▶ and label riding in its middle (draw it left to right)."""
    return [link(cid, "", NO_HEADS, src, tgt, kind="connect", metaclass="ConnectionUsage", parent=parent),
            on_line_marker(f"{cid}m", label, cid)]


def on_connection(title: str, label: str, head: str, kind: str) -> Entry:
    """flow-on-connection as a palette line: a connection with the flow or message ▶ already on it (D5)."""
    return Entry(title, [edge("2", "", edge_style(NO_HEADS), 0, 20, 160, 20, kind="connect", metaclass="ConnectionUsage"),
                         on_line_marker("3", label, "2", head=head, kind=kind)], 160, 40, edge=True)


def t_interconnection() -> Entry:
    cells = [
        node("2", "part", "vehicle : Vehicle", 7, 0, 640, 190, kind="part", metaclass="PartUsage", container=True),
        vertex("3", "fuelIn", port_style("left", "in"), 0, 0.5, 14, 14, parent="2", relative=True, offset=(-7, -7),
               kind="port", metaclass="PortUsage"),
        node("4", "part", "engine : Engine", 60, 60, 150, 70, kind="part", metaclass="PartUsage", parent="2", container=True),
        vertex("5", "fuelIn", port_style("left", "in"), 0, 0.5, 14, 14, parent="4", relative=True, offset=(-7, -7),
               kind="port", metaclass="PortUsage"),
        vertex("6", "torqueOut", port_style("right", "out"), 1, 0.5, 14, 14, parent="4", relative=True, offset=(-7, -7),
               kind="port", metaclass="PortUsage"),
        node("7", "part", "transmission : Transmission", 440, 60, 170, 70, kind="part", metaclass="PartUsage", parent="2",
             container=True),
        vertex("8", "torqueIn", port_style("left", "in"), 0, 0.5, 14, 14, parent="7", relative=True, offset=(-7, -7),
               kind="port", metaclass="PortUsage"),
        link("9", "", NO_HEADS, "3", "5", kind="connect", metaclass="ConnectionUsage", parent="2"),
        *flow_on_connection("10", "«flow» torque", "6", "8", parent="2"),
    ]
    return Entry("template · interconnection (parts, ports, flow)", cells, 647, 190)


def t_action_flow() -> Entry:
    dash = dict(kind="succession", metaclass="SuccessionAsUsage", dashed=DASH)
    branch = dict(dash, metaclass="TransitionUsage")  # a guarded or else branch out of a decision
    cells = [
        vertex("2", "", START, 0, 60, 20, 20, kind="start", metaclass="ActionUsage"),
        node("3", "action", "generateTorque", 60, 45, 140, 50, kind="action", metaclass="ActionUsage"),
        vertex("4", "", DIAMOND, 240, 55, 30, 30, kind="decide", metaclass="DecisionNode"),
        node("5", "action", "amplifyTorque", 320, 0, 140, 50, kind="action", metaclass="ActionUsage"),
        node("6", "action", "distributeTorque", 320, 90, 140, 50, kind="action", metaclass="ActionUsage"),
        vertex("7", "", DIAMOND, 500, 55, 30, 30, kind="merge", metaclass="MergeNode"),
        vertex("8", "", DONE, 570, 59, 22, 22, kind="done", metaclass="ActionUsage"),
        link("10", "", OPEN, "2", "3", **dash),
        link("11", "", OPEN, "3", "4", **dash),
        link("12", "[highLoad]", OPEN, "4", "5", **branch, at=f"{EXIT_TOP};{ENTRY_LEFT}"),
        link("13", "else", OPEN, "4", "6", **branch, at=f"{EXIT_BOTTOM};{ENTRY_LEFT}"),
        link("14", "", OPEN, "5", "7", **dash, at=f"{EXIT_RIGHT};{ENTRY_TOP}"),
        link("15", "", OPEN, "6", "7", **dash, at=f"{EXIT_RIGHT};{ENTRY_BOTTOM}"),
        link("16", "", OPEN, "7", "8", **dash),
    ]
    return Entry("template · action flow", cells, 592, 140)


def t_state_machine() -> Entry:
    trans = dict(kind="transition", metaclass="TransitionUsage", parent="2")
    cells = [
        node("2", "state def", "VehicleStates", 0, 0, 480, 200, usage=False, kind="state_def", metaclass="StateDefinition",
             container=True),
        vertex("3", "", START, 25, 100, 20, 20, parent="2", kind="start", metaclass="ActionUsage"),
        node("4", "state", "off", 90, 70, 120, 80, kind="state", metaclass="StateUsage", parent="2"),
        node("5", "state", "on", 330, 70, 120, 80, kind="state", metaclass="StateUsage", parent="2",
             compartments=[("state actions", ["entry startEngine;"])]),
        link("6", "", OPEN, "3", "4", kind="succession", metaclass="SuccessionAsUsage", parent="2"),
        link("7", "ignite [fuel &gt; 0]", OPEN, "4", "5", **trans,
             at="exitX=1;exitY=0.3;exitDx=0;exitDy=0;entryX=0;entryY=0.3;entryDx=0;entryDy=0;verticalAlign=bottom"),
        link("8", "stop / shutDown", OPEN, "5", "4", **trans,
             at="exitX=0;exitY=0.75;exitDx=0;exitDy=0;entryX=1;entryY=0.75;entryDx=0;entryDy=0;verticalAlign=bottom"),
    ]
    return Entry("template · state machine", cells, 480, 200)


def t_requirements() -> Entry:
    doc = ("doc", ["The vehicle mass shall be<br>less than 2000 kg."])
    up = "exitX=0.5;exitY=0;exitDx=0;exitDy=0;entryY=1;entryDy=0;entryDx=0;"
    cells = [
        node("2", "requirement", "vehicleMass : MassRequirement", 120, 0, 220, 85, kind="requirement",
             metaclass="RequirementUsage", compartments=[doc]),
        node("3", "part", "vehicle : Vehicle", 0, 180, 160, 50, kind="part", metaclass="PartUsage"),
        node("4", "verification", "massTest : MassTest", 300, 180, 160, 50, kind="verification",
             metaclass="VerificationCaseUsage"),
        link("5", "«satisfy»", OPEN, "3", "2", kind="satisfy", metaclass="SatisfyRequirementUsage", at=up + "entryX=0.3"),
        link("6", "«verify»", OPEN, "4", "2", kind="verify", metaclass="RequirementVerificationMembership", at=up + "entryX=0.7"),
    ]
    return Entry("template · requirement with satisfy and verify", cells, 460, 230)


def t_use_cases() -> Entry:
    cells = [
        vertex("2", "driver", ACTOR, 0, 25, 30, 60, kind="actor", metaclass="PartUsage"),
        node("3", "use case", "transportPassenger", 100, 30, 180, 50, kind="use_case", metaclass="UseCaseUsage"),
        node("4", "use case", "enterVehicle", 100, 150, 180, 50, kind="use_case", metaclass="UseCaseUsage"),
        node("5", "subject", "vehicle : Vehicle", 350, 30, 150, 50, kind="subject", metaclass="ReferenceUsage"),
        link("6", "", NO_HEADS, "2", "3", kind="connect", metaclass=None),
        link("7", "", NO_HEADS, "3", "5", kind="connect", metaclass=None),
        link("8", "«include»", OPEN, "3", "4", kind="include", metaclass="IncludeUseCaseUsage", at=DOWN),
    ]
    return Entry("template · use cases", cells, 500, 200)


def t_sequence() -> Entry:
    def at(y: float) -> str:
        return (f"exitX=0.5;exitY={y};exitDx=0;exitDy=0;exitPerimeter=0;"
                f"entryX=0.5;entryY={y};entryDx=0;entryDy=0;entryPerimeter=0;edgeStyle=none")
    cells = [
        vertex("2", keyword_label("part", "driver : Person"), LIFELINE, 0, 0, 150, 260, kind="part", metaclass="PartUsage"),
        vertex("3", keyword_label("part", "vehicle : Vehicle"), LIFELINE, 260, 0, 150, 260, kind="part", metaclass="PartUsage"),
        link("4", "«message»<br>ignite", MESSAGE, "2", "3", kind="message", metaclass="FlowUsage", at=at(0.38)),
        link("5", "«message»<br>ready", MESSAGE, "3", "2", kind="message", metaclass="FlowUsage", at=at(0.62)),
        link("6", "«message»<br>drive", MESSAGE, "2", "3", kind="message", metaclass="FlowUsage", at=at(0.84)),
    ]
    return Entry("template · sequence (messages between lifelines)", cells, 410, 260)


def t_packages() -> Entry:
    cells = [
        vertex("2", "VehicleModel", PACKAGE_TAB, 0, 0, 540, 230, kind="package", metaclass="Package"),
        vertex("3", "Structure", PACKAGE_TAB, 30, 50, 190, 150, parent="2", kind="package", metaclass="Package"),
        node("4", "part def", "Vehicle", 20, 60, 150, 50, usage=False, kind="part_def", metaclass="PartDefinition", parent="3"),
        vertex("5", "Behaviour", PACKAGE_TAB, 320, 50, 190, 150, parent="2", kind="package", metaclass="Package"),
        node("6", "action def", "ProvidePower", 20, 60, 150, 50, usage=False, kind="action_def", metaclass="ActionDefinition",
             parent="5"),
        link("7", "«import»", OPEN, "5", "3", kind="import", metaclass="MembershipImport", dashed="8 6", parent="2"),
    ]
    return Entry("template · packages with import", cells, 540, 230)


def templates() -> Palette:
    p = Palette("SysML-v2-7-Templates.xml", "SysML v2 · Starter templates")
    p.entries += [t_decomposition(), t_interconnection(), t_action_flow(), t_state_machine(), t_requirements(),
                  t_use_cases(), t_sequence(), t_packages()]
    return p


# ── Writers ─────────────────────────────────────────────────────────────
def model(cells: list[str]) -> str:
    return '<mxGraphModel><root><mxCell id="0"/><mxCell id="1" parent="0"/>' + "".join(cells) + "</root></mxGraphModel>"


#: Sidebar section names: at most ~24 characters, or draw.io cuts them ("SysML v2 · Requirements an…").
SIDEBAR = {
    "SysML-v2-1-Structure.xml": "SysML v2 · Structure",
    "SysML-v2-2-Behaviour.xml": "SysML v2 · Behaviour",
    "SysML-v2-3-Requirements.xml": "SysML v2 · Requirements",
    "SysML-v2-4-Relationships.xml": "SysML v2 · Relationships",
    "SysML-v2-5-Occurrences.xml": "SysML v2 · Occurrences",
    "SysML-v2-6-Views.xml": "SysML v2 · Views",
    "SysML-v2-7-Templates.xml": "SysML v2 · Templates",
    "SysML-v2.xml": "SysML v2",
}

#: The palettes by diagram type (libraries/by-diagram/): the same shapes again, arranged as the diagram an engineer
#: draws, in the order they reach for them. A shape is named by its title and copied as it is: nothing is drawn twice,
#: so a fix to a shape reaches both arrangements. A shape can sit in several of these palettes.
#: The section names say "diagram", not "SysML v2 · …": the by-kind palettes use those, and both sets can be loaded.
DIAGRAM_DIR = LIB_DIR / "by-diagram"
_PORTS_ALL_BORDERS = [f"port · {side} border · {d}" for side in ("left", "right", "top", "bottom")
                      for d in ("in", "out", "inout")]
_NOTES = ["comment", "annotation (comment link)"]
DIAGRAMS: list[tuple[str, str, list[str]]] = [
    ("SysML-v2-D1-Interconnection.xml", "Interconnection diagram", [
        "part", "part def", "part with compartments", "part with ports (example)", "part (reference)",
        *_PORTS_ALL_BORDERS,
        "port (no direction)", "port, conjugated (~)", "port (reference, on a nested part) · dotted",
        "connection", "interface", "flow", "flow on a connection", "binding", "n-ary connection dot",
        "proxy (feature on a border)",
        "item", "item def", "port def", "interface def", "connection def", "flow def",
        "connection (as a box)", "interface (as a box)", "allocate",
        *_NOTES, "template · interconnection (parts, ports, flow)",
    ]),
    ("SysML-v2-D2-ActionFlow.xml", "Action flow diagram", [
        "action", "action def", "perform action", "action with parameters (example)", "action (reference)",
        "parameter · left border · in", "parameter · right border · out", "parameter · top border · in",
        "parameter · bottom border · out", "parameter · left border · inout",
        "start", "done", "terminate", "fork", "join", "decide", "merge",
        "succession", "succession with guard", "transition from a decision", "else branch", "flow", "succession flow",
        "binding (action parameters)",
        "accept action", "send action", "assign action", "if action", "while loop", "for loop", "swimlane",
        "calc", "calc def", "perform",
        *_NOTES, "template · action flow",
    ]),
    ("SysML-v2-D3-Requirements.xml", "Requirements diagram", [
        "requirement", "requirement def", "requirement def with doc", "requirement (reference)",
        "satisfy", "verify", "dependency", "allocate", "subclassification (specializes)",
        "satisfy requirement (as a box)", "verify requirement",
        "part", "action",
        "constraint", "constraint def", "constraint (reference)", "assume constraint", "require constraint",
        "assert constraint", "assume", "require", "assert",
        "concern", "concern def", "stakeholder", "frame concern", "frame", "concern–stakeholder link",
        "verification", "verification def", "analysis", "analysis def",
        "package (name in tab)",
        *_NOTES, "template · requirement with satisfy and verify",
    ]),
    ("SysML-v2-D4-UseCase.xml", "Use case diagram", [
        "use case", "use case def", "actor", "actor (as a box)", "subject", "actor or subject link",
        "include use case", "include use case (as a box)", "subclassification (specializes)",
        "requirement", "part", "perform",
        *_NOTES, "template · use cases",
    ]),
    ("SysML-v2-D5-StateTransition.xml", "State machine diagram", [
        "state", "state def", "state with actions", "exhibit state", "state (reference)",
        "entry (where the state machine starts)", "entry action", "do action", "exit action",
        "transition", "transition from a decision", "else branch", "succession between states",
        "succession between states (dashed)",
        "start", "done", "decide", "fork", "join", "accept action", "send action", "exhibit",
        *_NOTES, "template · state machine",
    ]),
    ("SysML-v2-D6-Sequence.xml", "Sequence diagram", [
        "lifeline", "event on a lifeline", "message", "succession (sequence)", "message on a connection",
        "event occurrence", "event occurrence def", "event (occurrence → event)",
        "occurrence", "occurrence def", "occurrence (reference)", "individual def", "snapshot", "timeslice",
        "portion (occurrence ◖— snapshot/timeslice) ≈",
        *_NOTES, "template · sequence (messages between lifelines)",
    ]),
    ("SysML-v2-D7-General.xml", "General diagram", [
        "package (name in tab)", "package (name inside)", "package (imported)", "package (imported, name inside)",
        "part def", "part def with compartments", "part", "variation part def",
        "attribute def", "attribute", "attribute (reference)", "enum def", "enum (usage)",
        "item def", "port def", "action def", "requirement def",
        "subclassification (specializes)", "defined by (feature typing) ≈", "subsetting", "reference subsetting ≈",
        "redefinition ≈", "composite membership (owner → part)", "reference membership (owner → ref)",
        "owned membership (namespace → member)", "unowned membership (namespace → member)",
        "import", "import all members (::*)", "import recursively (::**)",
        "dependency", "n-ary dependency dot", "n-ary dependency · client link", "n-ary dependency · supplier link",
        "metadata def", "metadata (on an element)", "def with a user keyword (#)", "usage with a user keyword (#)",
        "view frame", "view frame with info compartments", "view def", "view", "viewpoint def", "viewpoint",
        "expose", "expose all members (::*)", "expose recursively (::**)",
        "comment", "documentation", "comment with keyword", "annotation (comment link)", "textual representation",
        "template · part decomposition", "template · packages with import",
    ]),
]
SIDEBAR.update({file: name for file, name, _ in DIAGRAMS})


def diagrams(palettes: list[Palette]) -> list[Palette]:
    """The by-diagram palettes, made of the shapes of *palettes* by title (DIAGRAMS)."""
    index: dict[str, Entry] = {}
    for p in palettes:
        for e in p.entries:
            if e.title in index and (index[e.title].cells, index[e.title].w, index[e.title].h) != (e.cells, e.w, e.h):
                raise ValueError(f"two different shapes are titled {e.title!r}: name one of them apart")
            index.setdefault(e.title, e)
    out = []
    for file, name, titles in DIAGRAMS:
        missing = [t for t in titles if t not in index]
        twice = sorted({t for t in titles if titles.count(t) > 1})
        if missing or twice:
            raise ValueError(f"{file}: no shape titled {missing}" if missing else f"{file}: listed twice {twice}")
        out.append(Palette(file, name, [index[t] for t in titles]))
    return out


def write_library(p: Palette, out_dir: Path = LIB_DIR) -> Path:
    items = [
        {"xml": compress(model(e.cells)), "w": e.w, "h": e.h, "aspect": "fixed" if e.w == e.h else "variable", "title": e.title}
        for e in p.entries
    ]
    out = out_dir / p.file
    text = json.dumps(items, ensure_ascii=False).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    title = attr(SIDEBAR.get(p.file, p.name))  # the sidebar section's name in draw.io
    out.write_text(f'<mxlibrary title="{title}">' + text + "</mxlibrary>", encoding="utf-8")
    return out


def _reid(cells: list[str], prefix: str) -> list[str]:
    """Make an entry's ids unique on the overview page (ids 2, 3, 4 → prefix-2, ...); parent 1 stays."""
    import re

    out = []
    for c in cells:
        c = re.sub(r'\bid="(\d+)"', lambda m: f'id="{prefix}-{m.group(1)}"', c)
        c = re.sub(r'\b(parent|source|target)="(\d+)"',
                   lambda m: m.group(0) if m.group(2) == "1" and m.group(1) == "parent" else f'{m.group(1)}="{prefix}-{m.group(2)}"', c)
        out.append(c)
    return out


def _shift(cells: list[str], dx: float, dy: float) -> list[str]:
    """Move an entry's top-level cells (parent 1) by dx, dy; children keep their place in their parent."""
    import re

    out = []
    for c in cells:
        if 'parent="1"' in c:
            if 'edge="1"' in c:
                c = re.sub(r'<mxPoint x="([\d.]+)" y="([\d.]+)" as="(source|target)Point"/>',
                           lambda m: f'<mxPoint x="{float(m.group(1)) + dx}" y="{float(m.group(2)) + dy}" as="{m.group(3)}Point"/>', c)
            else:
                c = re.sub(r'<mxGeometry x="([\d.]+)" y="([\d.]+)"',
                           lambda m: f'<mxGeometry x="{float(m.group(1)) + dx}" y="{float(m.group(2)) + dy}"', c, count=1)
        out.append(c)
    return out


def write_overview(palettes: list[Palette], out: Path | None = None, *, headings: bool = True,
                   boxes_file: Path | None = HERE / "tools" / "overview-boxes.json", review: bool = False) -> Path:
    """Every shape on one page, one band per palette, a caption under each.

    review: wide gutters for the side-by-side sheets, so each crop holds its shape's outside labels (port names,
    an actor's name) and nothing of its neighbours. The published overview keeps the compact layout."""
    caption = css("text;html=1;align=center;verticalAlign=top;whiteSpace=wrap", f"fontColor={MUTED};fontSize=10", "strokeColor=none;fillColor=none")
    heading = css("text;html=1;align=left;verticalAlign=middle", f"fontColor={INK};fontSize=16;fontStyle=1", "strokeColor=none;fillColor=none")
    width, cw, gap = 6 * 250, 250, 30
    cells: list[str] = []
    boxes: list[dict] = []  # where each shape sits (page units), for the side-by-side check with OMG's pictures
    y = 20
    n = 0
    for p in palettes:
        if headings:
            cells.append(vertex(f"h{n}", p.name, heading, 20, y, 600, 30))
            y += 50
        else:
            y += 10
        row_h = 0
        x = 0
        for e in p.entries:
            slot = cw * -(-(e.w + (170 if review else 50)) // cw)  # whole columns, at least one
            if x and x + slot > width:
                y += row_h + gap + (100 if review else 40)
                row_h, x = 0, 0
            n += 1
            x0 = 20 + x + (slot - 40 - e.w) / 2
            cells += _shift(_reid(e.cells, f"s{n}"), x0, y)
            below = 46 if review else 18  # review: room under the shape for a label hanging below it
            cells.append(vertex(f"c{n}", e.title, caption, 20 + x, y + e.h + below, slot - 40, 30))
            boxes.append({"title": e.title, "x": 20 + x, "y": y - (40 if review else 24), "w": slot - 40,
                          "h": e.h + (84 if review else 40)})
            row_h = max(row_h, e.h)
            x += slot
        y += row_h + gap + (130 if review else 70)
    # A white sheet from (0, 0): the export then starts at 0, 0, so a box maps to pixels as border + scale × units.
    y += 120
    sheet = vertex("sheet", "", "rounded=0;fillColor=#ffffff;strokeColor=none;editable=0;movable=0;selectable=0", 0, 0,
                   width + 40, y)
    if boxes_file:
        boxes_file.write_text(json.dumps({"width": width + 40, "height": y, "boxes": boxes}, ensure_ascii=False, indent=1),
                              encoding="utf-8")
    page = (
        '<mxfile host="build_library.py"><diagram id="overview" name="SysML v2 shapes">'
        '<mxGraphModel grid="1" gridSize="10" page="0" background="#ffffff"><root><mxCell id="0"/><mxCell id="1" parent="0"/>'
        + sheet + "".join(cells)
        + "</root></mxGraphModel></diagram></mxfile>"
    )
    out = out or HERE / "SysML-v2-shapes-overview.drawio"
    out.write_text(page, encoding="utf-8")
    return out


def main() -> None:
    LIB_DIR.mkdir(exist_ok=True)
    palettes = [structure(), behaviour(), requirements(), relationships(), occurrences(), views(), templates()]
    for p in palettes:
        print(f"{write_library(p).relative_to(HERE)}  ({len(p.entries)} shapes)")
    # The same shapes by diagram type (libraries/by-diagram/); listed first in the README.
    DIAGRAM_DIR.mkdir(exist_ok=True)
    by_diagram = diagrams(palettes)
    for p in by_diagram:
        print(f"{write_library(p, DIAGRAM_DIR).relative_to(HERE)}  ({len(p.entries)} shapes)")
    placed = {e.title for p in by_diagram for e in p.entries}
    rest = sorted({e.title for p in palettes for e in p.entries} - placed)
    print(f"by diagram: {len(placed)} different shapes; only in the by-kind palettes ({len(rest)}): {', '.join(rest)}")
    # B of the A/B test: the same shapes as ONE sidebar section (a shape in two palettes, e.g. flow, once).
    single = Palette("SysML-v2.xml", "SysML v2")
    seen: set[str] = set()
    for p in palettes:
        for e in p.entries:
            if e.title not in seen:
                seen.add(e.title)
                single.entries.append(e)
    SINGLE_DIR.mkdir(exist_ok=True)
    print(f"{write_library(single, SINGLE_DIR).relative_to(HERE)}  ({len(single.entries)} shapes)")
    print(write_overview(palettes).relative_to(HERE))
    # Traceability: every shape → the OMG pictures it re-draws; checked against OMG's own files when they are here.
    grammar = HERE / "reference" / "omg-bnf" / "SysML-graphical-bnf.kgbnf"
    images = HERE / "reference" / "omg-bnf-images"
    if grammar.exists() and images.exists():
        import traceability

        rows = traceability.rows(palettes, grammar, images)
        print(f"{traceability.write_csv(rows, HERE / 'traceability.csv').relative_to(HERE)}  ({len(rows)} rows, checked)")
    else:
        print("traceability: not checked (OMG's grammar and pictures are not in reference/; see SOURCES.md)")
    print(f"total: {sum(len(p.entries) for p in palettes)} shapes")


if __name__ == "__main__":
    main()
