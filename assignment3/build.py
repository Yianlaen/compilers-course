"""Render the diagrams and export assignment_3.pdf from the Markdown source.

Run from any directory: python assignment3/build.py [--figures-only]
With native dot, pandoc and xelatex installed, no Python packages are needed.
Fallback: install pypandoc_binary, typst, pymupdf in a virtual environment,
and npm install --prefix ~/.cache/compilers-course-tools @viz-js/viz.
COMPILERS_TOOLS can override that npm installation directory.
"""

import argparse
from pathlib import Path
import shutil
import subprocess
import tempfile


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--figures-only", action="store_true")
    args = parser.parse_args()
    root = Path(__file__).resolve().parent.parent
    diagrams = sorted((root / "assignment3/diagrams").glob("*.dot"))
    if shutil.which("dot"):
        for path in diagrams:
            subprocess.run(["dot", "-Tpng", "-Gdpi=220", str(path), "-o", str(path.with_suffix(".png"))], check=True)
    else:
        import pymupdf
        subprocess.run(["node", str(root / "assignment3/render.mjs"), *map(str, diagrams)], check=True)
        for path in diagrams:
            with pymupdf.open(path.with_suffix(".svg")) as svg:
                with pymupdf.open("pdf", svg.convert_to_pdf()) as pdf:
                    pdf[0].get_pixmap(matrix=pymupdf.Matrix(3, 3), alpha=False).save(path.with_suffix(".png"))
            path.with_suffix(".svg").unlink()
    print("Rendered three parse trees.")
    if args.figures_only:
        return
    pandoc = shutil.which("pandoc")
    if not pandoc:
        import pypandoc
        pandoc = pypandoc.get_pandoc_path()
    source = "assignment_3.md"
    output = root / "assignment_3.pdf"
    if shutil.which("xelatex"):
        subprocess.run([pandoc, source, "--pdf-engine=xelatex", "-V", "papersize:a4", "-V", "geometry:margin=20mm", "-V", "fontsize:10pt", "-o", str(output)], cwd=root, check=True)
    else:
        import typst
        with tempfile.TemporaryDirectory(prefix="assignment3-") as directory:
            intermediate = Path(directory) / "assignment.typ"
            subprocess.run([pandoc, source, "--standalone", "--to=typst", "-V", "papersize:a4", "-V", "fontsize:10pt", "-V", "mainfont:DejaVu Serif", "-o", str(intermediate)], cwd=root, check=True)
            # Images remain relative to the Markdown directory.
            document = intermediate.read_text().replace('"assignment3/diagrams/', '"/assignment3/diagrams/')
            document = document.replace("margin: (x: 1.25in, y: 1.25in)", "margin: (x: 20mm, y: 20mm)")
            document = document.replace("= Compilers Assignment 3", "#show table: set text(size: 8.5pt)\n\n= Compilers Assignment 3", 1)
            for heading in ("== Exercise 2", "== Exercise 4", "=== \\(c)\n<c-1>"):
                document = document.replace(heading, "#pagebreak()\n\n" + heading, 1)
            typst.compile(document.encode(), output=str(output), root=str(root))
    print(f"Built {output.name}.")


if __name__ == "__main__":
    main()
