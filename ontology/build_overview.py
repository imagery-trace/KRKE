"""Draw the ontology overview (classes, their main properties, the links between them).

  python3 ontology/build_overview.py

Writes docs/ontology-overview.svg and refreshes the copy between the
<!--OVERVIEW--> markers in index.html. imagery/index.html is rebuilt by
ontology/build_ontology_page.py, which imports svg() from here.
"""
import re

W, H = 1050, 630
# class: (x, y, w, [attribute lines]); the header line is the class name
BOX = {
    "Poem":             (20, 30, 230, ["genre"]),
    "SourceText":       (350, 30, 260, ["subclass of Text"]),
    "Translation":      (790, 30, 240, ["subclass of Text", "year · source · licence", "translator"]),
    "Line":             (350, 150, 260, ["lineNumber · text", "alignsTo (Line)", "hasEmotionalTurn", "connectionMode", "connectingDevice", "paradoxicalLogic"]),
    "Image":            (20, 330, 230, ["referentCategory", "symbolism", "conventionalConnotation (Tone)", "allusionSource"]),
    "ImageRealization": (350, 330, 260, ["surfaceForm", "sensoryModality", "presence", "contextualTone (Tone)", "presentationMode"]),
    "ImageRendering":   (790, 330, 200, ["outcome (RenderingOutcome)", "symbolismLost", "symbolismExplained"]),
    "LineRendering":    (790, 490, 240, ["juxtapositionBroken", "turnLost", "parallelismLost", "addedConnective"]),
}
FOCUS = "ImageRendering"


def height(n):
    return 44 + 16 * len(BOX[n][3])


def box(n):
    x, y, w, lines = BOX[n]
    h = height(n)
    cls = ' class="f"' if n == FOCUS else ""
    st = ' stroke="var(--seal,#b23a1c)" stroke-width="2"' if n == FOCUS else ' stroke="currentColor"'
    out = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="none"{st}/>',
           f'<text x="{x+10}" y="{y+27}" class="c{" f" if n == FOCUS else ""}">{n}</text>']
    for i, t in enumerate(lines):
        out.append(f'<text x="{x+10}" y="{y+48+16*i}" class="at">{t}</text>')
    return "\n".join(out)


def arrow(d, focus=False):
    m = "arf" if focus else "ar"
    s = ' stroke="var(--seal,#b23a1c)"' if focus else ' stroke="currentColor"'
    return f'<path d="{d}" fill="none"{s} marker-end="url(#{m})"/>'


def lab(x, y, t, anchor="start", focus=False):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" class="l{" f" if focus else ""}">{t}</text>'


def svg(standalone=False):
    p = []
    p.append(arrow("M 250 62 H 348"));            p.append(lab(300, 56, "hasText", "middle"))
    p.append(arrow("M 910 30 V 12 H 135 V 28"));   p.append(lab(520, 10, "translationOf", "middle"))
    p.append(arrow("M 480 94 V 148"));            p.append(lab(488, 126, "hasLine"))
    p.append(arrow("M 830 122 V 190 H 612"));     p.append(lab(720, 184, "hasLine", "middle"))
    p.append(arrow("M 480 330 V 292"));           p.append(lab(488, 316, "inLine"))
    p.append(arrow("M 348 380 H 252"));           p.append(lab(300, 374, "realizesImage", "middle"))
    p.append(arrow("M 788 356 H 612", True));     p.append(lab(724, 350, "sourceRealization", "middle", True))
    p.append(arrow("M 788 392 H 612", True));     p.append(lab(724, 386, "targetRealization", "middle", True))
    p.append(arrow("M 880 328 V 124", True));     p.append(lab(888, 240, "inTranslation", "start", True))
    p.append(arrow("M 1010 488 V 124"));          p.append(lab(1002, 440, "inTranslation", "end"))
    p.append(arrow("M 788 530 H 640 V 250 H 612")); p.append(lab(648, 498, "sourceLine")); p.append(lab(648, 512, "targetLine"))
    p += [box(n) for n in BOX]
    note_y = 490
    p.append(f'<text x="20" y="{note_y+16}" class="c">Annotation</text>')
    for i, t in enumerate(["ImageRealization, ImageRendering and", "LineRendering are annotations: each", "carries annotationMethod and annotator.", "A property named like a vocabulary takes", "its values from it (presence → Presence);", "other cases are shown in brackets."]):
        p.append(f'<text x="20" y="{note_y+40+16*i}" class="n">{t}</text>')
    style = ""
    if standalone:
        style = """<style>
svg{color:#1c1b18;--seal:#b23a1c;--paper:#f5f2eb}
@media (prefers-color-scheme:dark){svg{color:#ece8de;--seal:#e0674a;--paper:#161513}}
text{font-family:'IBM Plex Mono',Menlo,monospace;font-size:11px;fill:currentColor}
.at{fill:currentColor}.c{font-family:Newsreader,Georgia,serif;font-size:18px}.n{font-family:Newsreader,Georgia,serif;font-size:14px;fill:#76726a}
.f{fill:var(--seal)}.l{paint-order:stroke;stroke:var(--paper);stroke-width:4px}
</style>"""
    xmlns = ' xmlns="http://www.w3.org/2000/svg"' if standalone else ""
    return (f'<svg{xmlns} viewBox="0 0 {W} {H}" role="img" aria-label="Overview of the ontology: a poem has a source text and translations made of lines; image realizations occur in lines and realize images; an image rendering links a source and a target realization and carries the outcome; a line rendering links two lines.">'
            f'{style}<defs><marker id="ar" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L8 4L0 8z" fill="currentColor"/></marker>'
            f'<marker id="arf" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L8 4L0 8z" fill="var(--seal,#b23a1c)"/></marker></defs>\n'
            + "\n".join(p) + "\n</svg>")


if __name__ == "__main__":
    open("docs/ontology-overview.svg", "w").write('<?xml version="1.0" encoding="UTF-8"?>\n' + svg(True) + "\n")
    s = open("index.html").read()
    new = re.sub(r"<!--OVERVIEW-->.*<!--/OVERVIEW-->", lambda m: "<!--OVERVIEW-->" + svg() + "<!--/OVERVIEW-->", s, flags=re.S)
    open("index.html", "w").write(new)
    print("overview written", "(index.html has no markers yet)" if new == s and "<!--OVERVIEW-->" not in s else "")
