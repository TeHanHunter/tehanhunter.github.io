"""Build the academic CV and the homepage CV panels from cv-data.json."""

import argparse
from datetime import datetime, timezone
from html import escape
from itertools import groupby
import json
from pathlib import Path

import typst

ROOT = Path(__file__).resolve().parent.parent


def paper_text(paper):
    title = escape(paper["title"])
    if "url" in paper:
        title = f'<a href="{escape(paper["url"], quote=True)}">{title}</a>'
    return f'<em>{title}</em>. {escape(paper["citation"])}'


def entry_list(entries, render):
    lines = ['          <ul class="pub-list">']
    for entry in entries:
        lines.append(f'            <li data-cv-id="{escape(entry["id"])}">{render(entry)}</li>')
    lines.append("          </ul>")
    return lines


def telescope_text(entry):
    amount = entry.get("allocation_note", "")
    for unit in ("hours", "nights"):
        if unit in entry:
            amount = f'{entry[unit]:g} {unit}'
    program = [entry[k] for k in ("program_type", "program_id", "purpose") if entry.get(k)]
    return (f'<strong>{escape(entry["facility"])}</strong> — {escape(entry["role"])}, '
            f'{escape(amount)}, {escape(entry["semester_or_years"])}. {escape(" · ".join(program))}')


def activity_text(entry):
    if "teaching" in entry:
        activity = entry["teaching"]
        title = entry["title"]
    else:
        activity = entry
        title = entry["role"]
    dates = activity.get("dates", entry["dates"])
    return f'<strong>{escape(title)}</strong> — {escape(activity["description"])} · {escape(dates)}'


def cv_panels(data):
    def select(view):
        return [data["entries"][key] for key in data["views"][view]]

    def panel(title, contents):
        return ["        <details>", f"          <summary>{escape(title)}</summary>",
                *contents, "        </details>"]

    def awards(p):
        return f'<strong>{escape(p["title"])}</strong>, {escape(p["institution"])} · {escape(p["dates"])}'

    def talk(p):
        return f'<strong>{escape(p["event"])}</strong> — {escape(p["topic"])} · {escape(p["type"])} · {escape(p["date"])}'

    def skill(p):
        return f'<strong>{escape(p["category"])}</strong> — {escape(p["description"])}'

    def media(p):
        return f'<strong>{escape(p["outlet"])}</strong> · <a href="{escape(p["url"])}">{escape(p["title"])}</a> · {p["year"]}'

    papers = select("publication_list")
    all_papers = []
    for year, group in groupby(papers, key=lambda p: p["year"]):
        all_papers.append(f"          <h3>{year}</h3>")
        all_papers.extend(entry_list(group, paper_text))

    first_author = select("publications")
    lines = panel("Awards & honors", entry_list(select("awards"), awards))
    lines += panel(f"First-author publications & manuscripts ({len(first_author)})",
                   entry_list(first_author, paper_text))
    lines += panel(f"All publications ({len(papers)})", [
        '          <div id="publications" role="group" aria-label="All publications" tabindex="-1">',
        *("  " + line for line in all_papers),
        "          </div>",
    ])
    lines += panel("Awarded telescope time", entry_list(select("telescope_time"), telescope_text))
    lines += panel("Talks & posters", entry_list(select("presentations"), talk))
    activities = select("teaching") + select("service") + select("observing")
    lines += panel("Teaching, service & observing", entry_list(activities, activity_text))
    homepage_media = [p for p in select("media_coverage") if p.get("homepage", True)]
    lines += panel("Media coverage", entry_list(homepage_media, media))
    lines += panel("Skills", entry_list(select("skills"), skill))
    return "\n".join(lines)


def replace_list(page, name, items):
    start, end = f"<!-- BEGIN {name} -->", f"<!-- END {name} -->"
    if page.count(start) != 1 or page.count(end) != 1:
        raise ValueError(f"Expected one pair of {name} markers")
    before, rest = page.split(start)
    old, after = rest.split(end)
    indent = old.rsplit("\n", 1)[-1]
    return f"{before}{start}\n{items}\n{indent}{end}{after}"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--private", action="store_true",
                        help="build a separate local CV using records from _private/")
    args = parser.parse_args()
    data = json.loads((ROOT / "cv-data.json").read_text())
    revision = datetime.fromisoformat(data["updated"]).replace(tzinfo=timezone.utc)
    inputs = {}
    destination = ROOT / "Te_Han_CV.pdf"
    if args.private:
        destination = ROOT / "_private" / destination.name
        inquiries = json.loads((destination.parent / "media.json").read_text())
        if inquiries:
            inputs["inquiries"] = json.dumps(inquiries, ensure_ascii=False)
        private_time = destination.parent / "telescope-time.json"
        if private_time.exists():
            inputs["private-time"] = private_time.read_text()
    pdf = typst.compile(str(ROOT / "_cv/cv.typ"), root=str(ROOT), sys_inputs=inputs,
                        timestamp=int(revision.timestamp()), ignore_system_fonts=True)
    if not args.private:
        home = ROOT / "index.html"
        home.write_text(replace_list(home.read_text(), "CV panels", cv_panels(data)))
    destination.write_bytes(pdf)


if __name__ == "__main__":
    main()
