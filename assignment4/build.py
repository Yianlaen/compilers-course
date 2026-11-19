"""Export the Markdown answer as a PDF using Pandoc and Python's typst package."""

from pathlib import Path
import re
import shutil
import subprocess
import sys

import typst


ROOT = Path(__file__).resolve().parents[1]
PREAMBLE = """
#set page(paper: "a4", margin: (x: 17mm, y: 16mm), numbering: "1")
#set text(font: "DejaVu Serif", size: 10pt)
#set par(leading: 0.5em)
#show raw.where(block: false): it => box(text(font: "DejaVu Sans Mono", size: 8.8pt, it.text))
#show table: set text(size: 9pt)
#set table(inset: (x: 3pt, y: 1.6pt), stroke: none,
  fill: (x, y) => if calc.odd(y) { rgb("#f3f4f5") })
#show table.cell.where(y: 0): strong
#show figure.where(kind: table): set block(breakable: true)
"""

# Keep state numbers narrow and give dotted productions room to fit on one line.
COLUMNS = {
    "Nonterminal": "(22%, 41%, 37%)",
    "Production": "(10%, 33%, 18%, 22%, 17%)",
    "Step": "(8%, 30%, 33%, 29%)",
    "Symbols": "(7%, 24%, 18%, 27%, 24%)",
}


def format_table(match):
    original, align, header = match.groups()
    widths = original
    for label, columns in COLUMNS.items():
        if f"[{label}]" in header:
            widths = columns
            align = "left"
    if "[`$`]" in header:
        header = header.replace("table.header(", "table.header([], table.cell(colspan: 7)[ACTION], table.cell(colspan: 6)[GOTO], ")
        header = "table.vline(x: 8, stroke: 0.5pt + gray),\n    " + header
    return f"columns: {widths},\n    align: {align},\n    {header}"


def main():
    pandoc = shutil.which("pandoc")
    if not pandoc:
        import pypandoc
        pandoc = pypandoc.get_pandoc_path()
    source = ROOT / "assignment_4.md"
    output = Path(sys.argv[1]) if len(sys.argv) > 1 else source.with_suffix(".pdf")
    document = subprocess.check_output([pandoc, str(source), "-t", "typst", "--wrap=none"], text=True)
    document = re.sub(r"columns: ([^\n]+),\n    align: ([^\n]+),\n    (table.header\([^\n]+)", format_table, document)
    for heading in ("==== SLR parsing table", "=== 3. SLR parser moves", "== Exercise 2", "==== LR(1) GOTO transitions", "==== CLR parsing table", "=== 3. CLR parser moves", "== Appendix",
                    "=== FIRST, FOLLOW, and closure", "=== Canonical collection and parsing tables",
                    "=== Parser moves and output"):
        document = document.replace("\n" + heading, "\n#pagebreak()\n" + heading)
    typst.compile((PREAMBLE + document).encode(), root=str(ROOT), output=str(output))


if __name__ == "__main__":
    main()
