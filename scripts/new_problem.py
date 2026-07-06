"""Generate a Project Euler problem notebook from the minimal=N endpoint.

Fetches the verbatim statement, converts it to markdown (LaTeX preserved),
and writes notebooks/NNN-MMM/pNNN.ipynb with the standard cell layout.
Statements only — no solution code.
"""
from __future__ import annotations

import argparse
import html as _html
import re
import time
from pathlib import Path
from urllib.request import Request, urlopen

import nbformat
from nbformat.v4 import new_code_cell, new_markdown_cell, new_notebook

NOTEBOOKS_DIR = Path(__file__).resolve().parents[1] / "notebooks"
BASE_URL = "https://projecteuler.net/minimal={n}"


def batch_dir(n: int) -> Path:
    """Decade batch folder for problem n, e.g. notebooks/001-010."""
    start = ((n - 1) // 10) * 10 + 1
    return NOTEBOOKS_DIR / f"{start:03d}-{start + 9:03d}"


def html_to_markdown(html: str) -> str:
    """Convert a minimal-endpoint HTML fragment to markdown, keeping LaTeX."""
    text = re.sub(r"<p\b[^>]*>", "\n\n", html)
    text = re.sub(r"</p>", "\n\n", text)
    text = re.sub(r"<br\s*/?>", "\n", text)
    text = re.sub(r"<[^>]+>", "", text)        # drop any remaining tags
    text = _html.unescape(text)
    lines = [ln.rstrip() for ln in text.splitlines()]
    text = "\n".join(lines)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip()


def build_notebook(n: int, statement_md: str) -> nbformat.NotebookNode:
    """Build a notebook node with the standard 5-cell layout."""
    nb = new_notebook()
    nb.cells = [
        new_markdown_cell(statement_md),
        new_code_cell("import numpy as np"),
        new_code_cell(
            "# TEST: validate against the worked example in the statement first\n"
        ),
        new_code_cell(f"# Problem {n}: solution\n"),
        new_markdown_cell(
            "## 📦 Port targets\n\n"
            "_Filled at the end of the problem: what to extract, why it "
            "generalises, the interface, and the reference for the "
            "comparison test._"
        ),
    ]
    return nb


def fetch_statement(n: int, timeout: float = 15.0) -> str:
    """Fetch the raw statement fragment for problem n (network)."""
    req = Request(
        BASE_URL.format(n=n),
        headers={"User-Agent": "project-euler-learning/1.0"},
    )
    with urlopen(req, timeout=timeout) as resp:
        return resp.read().decode("utf-8")


def generate(n: int, *, overwrite: bool = False) -> Path:
    """Generate notebooks/NNN-MMM/pNNN.ipynb for problem n; return its path."""
    folder = batch_dir(n)
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / f"p{n:03d}.ipynb"
    if path.exists() and not overwrite:
        return path
    nb = build_notebook(n, html_to_markdown(fetch_statement(n)))
    nbformat.write(nb, path)
    return path


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate PE problem notebooks.")
    parser.add_argument("start", type=int)
    parser.add_argument("end", type=int, nargs="?")
    parser.add_argument("--delay", type=float, default=0.5)
    parser.add_argument("--overwrite", action="store_true")
    args = parser.parse_args()
    end = args.end or args.start
    for n in range(args.start, end + 1):
        path = batch_dir(n) / f"p{n:03d}.ipynb"
        if path.exists() and not args.overwrite:
            print(f"skip  p{n:03d} (exists)")
            continue
        generate(n, overwrite=args.overwrite)
        print(f"wrote p{n:03d}")
        if n != end:
            time.sleep(args.delay)


if __name__ == "__main__":
    main()
