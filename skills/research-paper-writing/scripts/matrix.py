"""Render a long-form evidence CSV as a Markdown comparison."""
import csv
import sys
from pathlib import Path


def render(path):
    cells, methods, dimensions = {}, {}, {}
    with Path(path).open(encoding="utf-8-sig", newline="") as stream:
        rows = csv.reader(stream)
        if next(rows, []) != ["method", "dimension", "value", "kind", "source"]:
            raise ValueError("Expected method,dimension,value,kind,source")
        for row in rows:
            m, d, value, kind, source = (x.strip() for x in row)
            if not m or not d or (m, d) in cells:
                raise ValueError(f"Missing or duplicate cell at line {rows.line_num}")
            if kind not in {"reported", "code", "measured", "inferred", "proposed", "unknown"}:
                raise ValueError(f"Invalid evidence kind at line {rows.line_num}")
            if kind == "unknown":
                if value:
                    raise ValueError("Unknown cells must leave value blank")
                value = "Unknown"
            elif not value or not source:
                raise ValueError(f"Missing value or source at line {rows.line_num}")
            methods[m] = dimensions[d] = None
            cells[m, d] = f"{value} ({kind}, {source})" if source else value
    if not cells:
        raise ValueError("Empty matrix")

    def line(items):
        return "| " + " | ".join(" ".join(x.splitlines()).replace("|", "&#124;") for x in items) + " |"

    yield line(["Method", *dimensions])
    yield line(["---"] * (1 + len(dimensions)))
    for method in methods:
        yield line([method, *(cells.get((method, d), "Unknown") for d in dimensions)])


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Usage: python3 matrix.py evidence.csv")
    try:
        print("\n".join(render(sys.argv[1])))
    except (ValueError, OSError, csv.Error) as exc:
        sys.exit(str(exc))
