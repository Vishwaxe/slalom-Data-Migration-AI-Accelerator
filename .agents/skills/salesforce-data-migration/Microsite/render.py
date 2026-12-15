"""Render verified, read-only Salesforce assessment results as an offline HTML report."""

import argparse
from html import escape
import json
import math
import os
from pathlib import Path
import shutil
import tempfile


HERE = Path(__file__).resolve().parent


def cell(value):
    if value is None:
        return "Unavailable"
    if isinstance(value, bool):
        return "Yes" if value else "No"
    if isinstance(value, (str, int, float)):
        return escape(str(value))
    raise ValueError("Table cells must be text, numbers, booleans, or null.")


def table(title, headers, rows, groups=()):
    width = len(headers)
    group_header = ""
    if groups:
        if sum(size for _, size in groups) != width:
            raise ValueError(f"{title} column groups do not cover the table.")
        group_header = "<tr>" + "".join(
            f'<th scope="colgroup" colspan="{size}">{cell(label)}</th>'
            for label, size in groups
        ) + "</tr>"
    heading = "".join(f'<th scope="col">{cell(label)}</th>' for label in headers)
    body = []
    for row in rows:
        if not isinstance(row, list) or len(row) != width:
            raise ValueError(f"{title} requires {width} cells per row.")
        body.append("<tr>" + "".join(f"<td>{cell(value)}</td>" for value in row) + "</tr>")
    if not body:
        body.append(f'<tr><td colspan="{width}">No rows reported.</td></tr>')
    columns = "".join(
        f'<colgroup class="group-{index}" span="{size}"></colgroup>'
        for index, (_, size) in enumerate(groups)
    )
    return (
        f'<div class="table-scroll" role="region" aria-label="{escape(title, quote=True)}" tabindex="0">'
        f'<table><caption>{escape(title)}</caption>{columns}<thead>{group_header}<tr>{heading}</tr>'
        f'</thead><tbody>{"".join(body)}</tbody></table></div>'
    )


def section(name, content):
    return f"<section><h2>{escape(name)}</h2>{content}</section>"


def notes(values):
    return "<ul>" + "".join(f"<li>{cell(value)}</li>" for value in values) + "</ul>"


def percent(value):
    if value is None:
        return None
    if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value) or not 0 <= value <= 100:
        raise ValueError("Percentages must be numeric values from 0 to 100 or null.")
    return f"{value:g}%"


def profile(data):
    metrics = [[label, count, percent(share)] for label, count, share in data["metrics"]]
    fields = [[label, api, populated, missing, percent(rate)]
              for label, api, populated, missing, rate in data["fields"]]
    bars = []
    for label, _, _, _, rate in data["fields"]:
        if rate is not None:
            bars.append(
                f'<li class="sl-mbar" data-value="{rate}"><div class="sl-mbar-head">'
                f'<span class="sl-mbar-label">{cell(label)}</span>'
                f'<span class="sl-mbar-value">{percent(rate)}</span></div></li>'
            )
        if len(bars) == 5:
            break
    metrics_view = table("Record totals and quality checks", ["Metric", "Count", "Share of records"], metrics)
    months = table("Records created by month", ["Month (UTC)", "Records", "Period status"], data["months"])
    reconciliation = table("Monthly reconciliation", ["Metric", "Count"], data["reconciliation"])
    left = section("Record totals and quality checks", metrics_view)
    right = section("Records created by month", months + reconciliation)
    bars_view = '<ul class="sl-mbars" data-sl="bars" data-max="100">' + "".join(bars) + "</ul>" if bars else ""
    completeness = table("Field completeness", ["Field", "API name", "Populated", "Missing", "% populated"], fields)
    return (
        f'<div class="profile-grid">{left}{right}</div>'
        + section("Field completeness", bars_view + completeness)
        + section("Definitions", notes(data["definitions"]))
    )


def mapping(data):
    headers = ["API name", "Field label", "Type (length or object)", "Action", "Transformation or validation rule",
               "API name", "Field label", "Type (length or object)", "Required"]
    groups = (("Source", 3), ("Transformation", 2), ("Target", 4))
    result = section("Field mapping", table("Field mapping", headers, data["fields"], groups))
    if "picklists" in data:
        picklist_headers = ["API name", "Value label", "API value", "Default", "Value rule",
                            "API name", "Value label", "API value", "Default"]
        groups = (("Source", 4), ("Transformation", 1), ("Target", 4))
        result += section("Picklist values", table("Picklist values", picklist_headers, data["picklists"], groups))
    if data.get("decisions"):
        result += section("Unresolved decisions", notes(data["decisions"]))
    return result


def wave_plan(data):
    waves = data["waves"]
    if not waves:
        raise ValueError("A wave plan requires at least one wave.")
    overview = [[wave["name"], len(wave["steps"]), wave["exit_condition"]] for wave in waves]
    steps = []
    for wave in waves:
        name = cell(wave["name"])
        count = len(wave["steps"])
        step_count = f"{count} step" if count == 1 else f"{count} steps"
        detail = table(f'Steps for {wave["name"]}', ["Step and object", "Parent resolution and load action"], wave["steps"])
        steps.append(
            f'<section data-label="{name}" data-meta="{step_count}">'
            f'<h3>{name}</h3><p>{cell(wave["exit_condition"])}</p>{detail}</section>'
        )
    load_order = "".join(steps)
    if 3 <= len(waves) <= 6:
        load_order = '<div class="sl-px" data-sl="phases" data-default="0" aria-label="Migration waves">' + load_order + "</div>"
    dependencies = table("Required external parents", ["Object", "Required reference", "External parent"], data["prerequisites"])
    return (
        section("Wave sequence", table("Wave sequence", ["Wave", "Count", "Exit condition"], overview))
        + section("Release gates", notes(data["release_gates"]))
        + section("Object load order", load_order)
        + section("Dependencies to resolve before cutover", dependencies + notes(data["deferred_updates"]))
        + section("Source references", notes(data["sources"]))
    )


RENDERERS = {"profiling": profile, "mapping": mapping, "wave-planning": wave_plan}


def metadata(rows):
    return "<dl>" + "".join(f"<div><dt>{cell(label)}</dt><dd>{cell(value)}</dd></div>" for label, value in rows) + "</dl>"


def render(data):
    title = cell(data["title"])
    content = RENDERERS[data["workflow"]](data)
    gaps = section("Evidence gaps", notes(data["gaps"])) if data.get("gaps") else ""
    return f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title}</title>
  <link rel="stylesheet" href="components/slalom-components.css">
  <link rel="stylesheet" href="report.css">
  <script src="components/slalom-components.js" defer></script>
</head>
<body class="sl-tone-cyan">
  <a class="skip-link" href="#report">Skip to report</a>
  <header class="report-header"><div class="container">
    <img src="assets/logos/slalom-logo-white-RGB.svg" alt="Slalom" width="92">
    <h1>{title}</h1>
    {metadata(data["metadata"])}
  </div></header>
  <main id="report" class="container" tabindex="-1">
    {content}
    {gaps}
  </main>
</body>
</html>
"""


def copy_brand(source, destination):
    for relative in (
        "components/slalom-components.css",
        "components/slalom-components.js",
        "assets/logos/slalom-logo-white-RGB.svg",
    ):
        target = destination / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(source / relative, target)
    fonts = source / "assets/fonts"
    paths = list(fonts.rglob("*.woff2")) + list(fonts.rglob("*.woff"))
    if not paths:
        raise ValueError("No Slalom Sans webfonts found under assets/fonts in the selected brand pack.")
    for path in paths:
        target = destination / "assets/fonts" / path.relative_to(fonts)
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(path, target)


def filesystem_path(path):
    """Keep deep brand-pack paths usable when Windows long paths are disabled."""
    resolved = os.path.abspath(path)
    if os.name != "nt" or resolved.startswith("\\\\?\\"):
        return Path(resolved)
    if resolved.startswith("\\\\"):
        return Path("\\\\?\\UNC\\" + resolved[2:])
    return Path("\\\\?\\" + resolved)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", required=True, type=Path, help="Verified assessment results as JSON")
    parser.add_argument("--brand-pack", required=True, type=Path, help="Authorized branding/packs/slalom directory")
    parser.add_argument("--output", required=True, type=Path, help="New directory for the HTML report and local assets")
    args = parser.parse_args()
    try:
        output = filesystem_path(args.output)
        if output.exists() or output.is_symlink():
            raise ValueError("Choose a new output directory.")
        data = json.loads(filesystem_path(args.input).read_text(encoding="utf-8-sig"))
        page = render(data)
        output.parent.mkdir(parents=True, exist_ok=True)
        with tempfile.TemporaryDirectory(prefix=".migration-report-", dir=output.parent) as temp:
            staging = Path(temp) / "report"
            staging.mkdir()
            copy_brand(filesystem_path(args.brand_pack), staging)
            shutil.copyfile(HERE / "report.css", staging / "report.css")
            (staging / "index.html").write_text(page, encoding="utf-8")
            staging.rename(output)
    except (OSError, ValueError, KeyError, TypeError) as exc:
        parser.exit(1, f"Could not render report: {exc}\n")
    print(args.output / "index.html")


if __name__ == "__main__":
    main()
