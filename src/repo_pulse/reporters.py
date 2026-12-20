import json
from typing import List
from .audit import RepoHealth


def format_markdown(items: List[RepoHealth]) -> str:
    if not items:
        return "No repositories matched."
    lines = [
        "| Repository | Lang | Stars | Pushed | Score | Missing |",
        "| --- | --- | --- | --- | --- | --- |",
    ]
    for item in items:
        miss = ", ".join(item.missing) if item.missing else "none"
        name_cell = f"[{item.name}]({item.url})" if item.url else item.name
        lines.append(f"| {name_cell} | {item.language} | {item.stars} | {item.pushed_at} | {item.score}/100 | {miss} |")
    return "\n".join(lines)


def format_table(items: List[RepoHealth]) -> str:
    if not items:
        return "No repositories matched."
    rows = [("Repository", "Lang", "Stars", "Pushed", "Score", "Missing")]
    for item in items:
        miss = ", ".join(item.missing) if item.missing else "none"
        rows.append((item.name[:28], item.language[:12], str(item.stars), item.pushed_at, f"{item.score}/100", miss))
    widths = [max(len(r[i]) for r in rows) for i in range(len(rows[0]))]
    out = []
    for idx, row in enumerate(rows):
        out.append("  ".join(val.ljust(widths[i]) for i, val in enumerate(row)))
        if idx == 0:
            out.append("  ".join("-" * w for w in widths))
    return "\n".join(out)


def format_json(items: List[RepoHealth]) -> str:
    avg_score = round(sum(i.score for i in items) / len(items), 1) if items else 0.0
    return json.dumps(
        {"count": len(items), "average_score": avg_score, "repositories": [i.to_dict() for i in items]},
        indent=2,
    )
