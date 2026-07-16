"""Reorder topic clusters: beginner → real world → syllabus → exam."""
from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SUBJECTS = ROOT / "subjects"


def extract_div(html: str, class_name: str, start_at: int = 0) -> tuple[str | None, int, int]:
    """Return (block, start, end) for first div.class_name at/after start_at."""
    marker = f'<div class="{class_name}">'
    start = html.find(marker, start_at)
    if start < 0:
        return None, -1, -1
    i = start + len(marker)
    depth = 1
    while i < len(html) and depth:
        next_open = html.find("<div", i)
        next_close = html.find("</div>", i)
        if next_close < 0:
            return None, -1, -1
        if next_open != -1 and next_open < next_close:
            depth += 1
            i = next_open + 4
        else:
            depth -= 1
            i = next_close + len("</div>")
    return html[start:i], start, i


def wrap_syllabus(text: str) -> str:
    text = text.strip()
    if not text:
        return ""
    if 'class="syllabus-scope"' in text:
        return text
    return (
        '<div class="syllabus-scope">\n'
        '          <div class="syllabus-scope-label">Syllabus scope</div>\n'
        f"          {text}\n"
        "        </div>"
    )


def reorder_cluster(chunk: str) -> str:
    """Reorder one topic cluster that contains noob + exam + real (any order)."""
    noob, ns, ne = extract_div(chunk, "noob-box")
    exam, es, ee = extract_div(chunk, "exam-dive")
    real, rs, re_ = extract_div(chunk, "real-world")
    if not noob or not exam or not real:
        return chunk

    # Remove the three blocks from chunk, keep prefix (h3 + syllabus) and any suffix
    spans = sorted([(ns, ne), (es, ee), (rs, re_)])
    prefix = chunk[: spans[0][0]]
    # Between/after blocks shouldn't matter if we only have the three
    # Reconstruct prefix = everything before first of the three boxes
    # Suffix = everything after last of the three
    suffix = chunk[spans[-1][1] :]
    # Also capture middle text between boxes that isn't a box (unlikely)
    syllabus = prefix.strip()
    # If prefix starts with h3, keep h3 separate
    h3_m = re.match(r"(<h3>.*?</h3>\s*)(.*)", syllabus, re.DOTALL)
    if h3_m:
        h3 = h3_m.group(1)
        syllabus_body = h3_m.group(2).strip()
    else:
        h3 = ""
        syllabus_body = syllabus

    parts = []
    if h3:
        parts.append(h3.rstrip() + "\n")
    parts.append(noob)
    parts.append("\n")
    parts.append(real)
    parts.append("\n")
    if syllabus_body:
        parts.append(wrap_syllabus(syllabus_body))
        parts.append("\n")
    parts.append(exam)
    if suffix.strip():
        parts.append(suffix)
    else:
        parts.append("\n")
    return "".join(parts)


def process_unit_inner(inner: str) -> str:
    """Split unit into header + topic clusters and reorder each cluster."""
    # Header: unit-header div
    m = re.match(r"(\s*<div class=\"unit-header\">.*?</div>\s*)(.*)", inner, re.DOTALL)
    if m:
        header, rest = m.group(1), m.group(2)
    else:
        header, rest = "", inner

    # Find all noob-box positions; cluster = from previous h3/start to after real-world
    # Simpler: repeatedly find next noob; expand to include preceding h3/p and following exam+real
    result = [header]
    pos = 0
    while True:
        noob, ns, ne = extract_div(rest, "noob-box", pos)
        if noob is None:
            result.append(rest[pos:])
            break

        # Cluster start: previous h3 before this noob, or pos
        h3_start = rest.rfind("<h3>", pos, ns)
        cluster_start = h3_start if h3_start >= pos else pos

        # Need exam and real after this noob (order may vary)
        exam, es, ee = extract_div(rest, "exam-dive", ns)
        real, rs, re_ = extract_div(rest, "real-world", ns)
        if exam is None or real is None:
            # Can't reorder this one
            result.append(rest[pos:ne])
            pos = ne
            continue

        cluster_end = max(ee, re_)
        # Include any whitespace after
        while cluster_end < len(rest) and rest[cluster_end] in " \t\r\n":
            cluster_end += 1

        # Text before cluster
        result.append(rest[pos:cluster_start])
        cluster = rest[cluster_start:cluster_end]
        result.append(reorder_cluster(cluster))
        pos = cluster_end

    return "".join(result)


def process_file(path: Path) -> bool:
    original = path.read_text(encoding="utf-8")
    unit_re = re.compile(
        r'(<section class="syllabus-unit">)(.*?)(</section>)',
        re.DOTALL,
    )

    def repl(m: re.Match) -> str:
        return m.group(1) + process_unit_inner(m.group(2)) + m.group(3)

    updated = unit_re.sub(repl, original)
    if updated == original:
        return False
    path.write_text(updated, encoding="utf-8")
    return True


def main() -> None:
    for path in sorted(SUBJECTS.glob("*.html")):
        ok = process_file(path)
        print(("reordered" if ok else "unchanged") + f": {path.name}")


if __name__ == "__main__":
    main()
