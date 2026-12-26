#!/usr/bin/env python3
"""Build dist/BAXU1133_Phishing_Awareness_Report.pdf from docs/project-report.md."""

from __future__ import annotations

import argparse
import html
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_MD = ROOT / "docs" / "project-report.md"
DEFAULT_PDF = ROOT / "dist" / "BAXU1133_Phishing_Awareness_Report.pdf"

NAVY = "#0B1F3A"
AMBER = "#E0A106"
INK = "#1C2330"
MUTED = "#5C6B7A"
RULE = "#D7DDE5"
PAPER = "#FFFFFF"


def read_markdown(path: Path) -> str:
    if not path.is_file():
        raise FileNotFoundError(f"Markdown not found: {path}")
    return path.read_text(encoding="utf-8")


def inline_md(text: str) -> str:
    text = html.escape(text, quote=False)
    text = re.sub(r"`([^`]+)`", r"<code>\1</code>", text)
    text = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"(?<!\*)\*([^*]+)\*(?!\*)", r"<em>\1</em>", text)
    return text


def markdown_to_html(md: str) -> str:
    lines = md.replace("\r\n", "\n").split("\n")
    body: list[str] = []
    i = 0
    in_ul = False
    para: list[str] = []

    def close_ul() -> None:
        nonlocal in_ul
        if in_ul:
            body.append("</ul>")
            in_ul = False

    def flush_para() -> None:
        nonlocal para
        if para:
            body.append("<p>" + inline_md(" ".join(para)) + "</p>")
            para = []

    def parse_table(start: int) -> tuple[str, int]:
        rows: list[list[str]] = []
        j = start
        while j < len(lines) and lines[j].strip().startswith("|"):
            raw = lines[j].strip()
            cells = [c.strip() for c in raw.strip("|").split("|")]
            rows.append(cells)
            j += 1
        if len(rows) >= 2 and all(re.fullmatch(r":?-{3,}:?", c.replace(" ", "")) for c in rows[1]):
            header, data = rows[0], rows[2:]
        else:
            header, data = rows[0], rows[1:]
        thead = "".join(f"<th>{inline_md(c)}</th>" for c in header)
        tbody = []
        for row in data:
            while len(row) < len(header):
                row.append("")
            tbody.append("<tr>" + "".join(f"<td>{inline_md(c)}</td>" for c in row[: len(header)]) + "</tr>")
        table = (
            '<div class="table-wrap"><table>'
            f"<thead><tr>{thead}</tr></thead>"
            f"<tbody>{''.join(tbody)}</tbody>"
            "</table></div>"
        )
        return table, j

    while i < len(lines):
        line = lines[i]
        stripped = line.strip()

        if stripped.startswith("|"):
            flush_para()
            close_ul()
            table_html, i = parse_table(i)
            body.append(table_html)
            continue

        if stripped == "---":
            flush_para()
            close_ul()
            body.append('<hr class="rule" />')
            i += 1
            continue

        heading = re.match(r"^(#{1,3})\s+(.*)$", stripped)
        if heading:
            flush_para()
            close_ul()
            level = len(heading.group(1))
            text = inline_md(heading.group(2))
            if level == 1:
                body.append(f"<h1>{text}</h1>")
            elif level == 2:
                body.append(f'<h2 id="s{i}">{text}</h2>')
            else:
                body.append(f"<h3>{text}</h3>")
            i += 1
            continue

        bullet = re.match(r"^[-*]\s+(.*)$", stripped)
        numbered = re.match(r"^(\d+)\.\s+(.*)$", stripped)
        if bullet or numbered:
            flush_para()
            if not in_ul:
                body.append("<ul>" if bullet else "<ol>")
                in_ul = True
            item = bullet.group(1) if bullet else numbered.group(2)
            tag_open = "<ul>" if bullet else "<ol>"
            if body[-1] not in ("<ul>", "<ol>") and not body[-1].startswith("<li"):
                pass
            if bullet and body[-1] == "<ol>":
                body[-1] = "</ol>"
                body.append("<ul>")
            if numbered and body[-1] == "<ul>":
                body[-1] = "</ul>"
                body.append("<ol>")
            if not any(body[-1].startswith(t) for t in ("<ul>", "<ol>", "<li")):
                body.append(tag_open)
            body.append(f"<li>{inline_md(item)}</li>")
            i += 1
            continue

        if stripped == "":
            flush_para()
            close_ul()
            i += 1
            continue

        if in_ul:
            close_ul()
        para.append(stripped)
        i += 1

    flush_para()
    close_ul()

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8" />
  <title>BAXU1133 Phishing Awareness Report</title>
  <style>
    @page {{
      size: A4;
      margin: 18mm 16mm 20mm 16mm;
      @top-left {{
        content: "BAXU1133  ·  Pause. Verify. Report.";
        font-family: "Segoe UI", Calibri, "Helvetica Neue", Arial, sans-serif;
        font-size: 8.5pt;
        color: {MUTED};
        letter-spacing: 0.04em;
      }}
      @top-right {{
        content: "Cybersecurity Awareness";
        font-family: "Segoe UI", Calibri, "Helvetica Neue", Arial, sans-serif;
        font-size: 8.5pt;
        color: {MUTED};
      }}
      @bottom-center {{
        content: counter(page);
        font-family: "Segoe UI", Calibri, "Helvetica Neue", Arial, sans-serif;
        font-size: 9pt;
        color: {NAVY};
      }}
      @bottom-right {{
        content: "Awareness campaign only  ·  defanged IOCs";
        font-family: "Segoe UI", Calibri, "Helvetica Neue", Arial, sans-serif;
        font-size: 7.5pt;
        color: {MUTED};
      }}
    }}
    html, body {{
      background: {PAPER};
      color: {INK};
      font-family: "Segoe UI", Calibri, "Helvetica Neue", Arial, sans-serif;
      font-size: 10.5pt;
      line-height: 1.45;
    }}
    h1 {{
      color: {NAVY};
      font-size: 22pt;
      line-height: 1.2;
      letter-spacing: -0.02em;
      margin: 0 0 8mm 0;
      padding-bottom: 4mm;
      border-bottom: 3px solid {AMBER};
    }}
    h2 {{
      color: {NAVY};
      font-size: 13.5pt;
      margin: 8mm 0 3mm 0;
      page-break-after: avoid;
      border-left: 4px solid {AMBER};
      padding-left: 3mm;
    }}
    h3 {{
      color: {NAVY};
      font-size: 11.5pt;
      margin: 5mm 0 2mm 0;
      page-break-after: avoid;
    }}
    p {{ margin: 0 0 3mm 0; }}
    ul, ol {{ margin: 0 0 3.5mm 5mm; padding: 0; }}
    li {{ margin: 0 0 1.2mm 0; }}
    strong {{ color: {NAVY}; }}
    code {{
      font-family: Consolas, "Courier New", monospace;
      font-size: 8.8pt;
      background: #F4F7FB;
      color: {NAVY};
      padding: 0 0.25em;
      border-radius: 2px;
    }}
    hr.rule {{
      border: 0;
      border-top: 1px solid {RULE};
      margin: 5mm 0;
    }}
    .table-wrap {{
      margin: 0 0 5mm 0;
      page-break-inside: avoid;
    }}
    table {{
      width: 100%;
      border-collapse: collapse;
      font-size: 9pt;
    }}
    th {{
      background: {NAVY};
      color: {PAPER};
      text-align: left;
      padding: 2.2mm 2.4mm;
      font-weight: 600;
    }}
    td {{
      border-bottom: 1px solid {RULE};
      padding: 2mm 2.4mm;
      vertical-align: top;
    }}
    tr:nth-child(even) td {{ background: #F7F9FC; }}
  </style>
</head>
<body>
{''.join(body)}
</body>
</html>
"""


def build_with_weasyprint(html_doc: str, pdf_path: Path) -> None:
    from weasyprint import HTML  # type: ignore

    HTML(string=html_doc, base_url=str(ROOT)).write_pdf(str(pdf_path))


def build_with_reportlab(md: str, pdf_path: Path) -> None:
    from reportlab.lib import colors
    from reportlab.lib.enums import TA_JUSTIFY, TA_LEFT
    from reportlab.lib.pagesizes import A4
    from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
    from reportlab.lib.units import mm
    from reportlab.platypus import (
        KeepTogether,
        ListFlowable,
        ListItem,
        PageBreak,
        Paragraph,
        Preformatted,
        SimpleDocTemplate,
        Spacer,
        Table,
        TableStyle,
        HRFlowable,
    )

    navy = colors.HexColor(NAVY)
    amber = colors.HexColor(AMBER)
    ink = colors.HexColor(INK)
    muted = colors.HexColor(MUTED)
    rule = colors.HexColor(RULE)
    stripe = colors.HexColor("#F7F9FC")

    styles = getSampleStyleSheet()
    styles.add(
        ParagraphStyle(
            name="CoverH1",
            fontName="Times-Bold",
            fontSize=22,
            leading=26,
            textColor=navy,
            spaceAfter=10,
        )
    )
    styles.add(
        ParagraphStyle(
            name="H2Navy",
            fontName="Times-Bold",
            fontSize=13,
            leading=17,
            textColor=navy,
            spaceBefore=14,
            spaceAfter=6,
            borderPadding=3,
        )
    )
    styles.add(
        ParagraphStyle(
            name="H3Navy",
            fontName="Times-Bold",
            fontSize=11,
            leading=14,
            textColor=navy,
            spaceBefore=8,
            spaceAfter=4,
        )
    )
    styles.add(
        ParagraphStyle(
            name="BodyJust",
            fontName="Times-Roman",
            fontSize=10,
            leading=14,
            textColor=ink,
            alignment=TA_JUSTIFY,
            spaceAfter=6,
        )
    )
    styles.add(
        ParagraphStyle(
            name="Cell",
            fontName="Times-Roman",
            fontSize=8,
            leading=11,
            textColor=ink,
            alignment=TA_LEFT,
        )
    )
    styles.add(
        ParagraphStyle(
            name="CellHead",
            fontName="Times-Bold",
            fontSize=8,
            leading=11,
            textColor=colors.white,
        )
    )
    styles.add(
        ParagraphStyle(
            name="BulletBody",
            fontName="Times-Roman",
            fontSize=10,
            leading=13,
            textColor=ink,
        )
    )
    styles.add(
        ParagraphStyle(
            name="FooterStyle",
            fontName="Times-Roman",
            fontSize=8,
            textColor=muted,
        )
    )

    def rl_inline(text: str) -> str:
        text = html.escape(text, quote=False)
        text = re.sub(r"`([^`]+)`", r"<font face='Courier' size='8'>\1</font>", text)
        text = re.sub(r"\*\*([^*]+)\*\*", r"<b>\1</b>", text)
        text = re.sub(r"(?<!\*)\*([^*]+)\*(?!\*)", r"<i>\1</i>", text)
        return text

    def on_page(canvas, doc) -> None:
        canvas.saveState()
        width, height = A4
        canvas.setFillColor(navy)
        canvas.rect(0, height - 10 * mm, width, 10 * mm, fill=1, stroke=0)
        canvas.setFillColor(amber)
        canvas.rect(0, height - 11.2 * mm, width, 1.2 * mm, fill=1, stroke=0)
        canvas.setFillColor(colors.white)
        canvas.setFont("Times-Roman", 8)
        canvas.drawString(16 * mm, height - 6.5 * mm, "BAXU1133  |  Pause. Verify. Report.")
        canvas.drawRightString(width - 16 * mm, height - 6.5 * mm, "Cybersecurity Awareness")
        canvas.setFillColor(navy)
        canvas.rect(0, 0, width, 12 * mm, fill=1, stroke=0)
        canvas.setFillColor(amber)
        canvas.rect(0, 12 * mm, width, 1 * mm, fill=1, stroke=0)
        canvas.setFillColor(colors.white)
        canvas.setFont("Times-Roman", 8)
        canvas.drawString(16 * mm, 5 * mm, "Awareness campaign only  ·  defanged IOCs")
        canvas.drawRightString(width - 16 * mm, 5 * mm, f"{doc.page}")
        canvas.restoreState()

    story = []
    lines = md.replace("\r\n", "\n").split("\n")
    i = 0
    bullets: list[str] = []
    numbered: list[str] = []
    para: list[str] = []

    def flush_para() -> None:
        nonlocal para
        if para:
            story.append(Paragraph(rl_inline(" ".join(para)), styles["BodyJust"]))
            para = []

    def flush_lists() -> None:
        nonlocal bullets, numbered
        if bullets:
            story.append(
                ListFlowable(
                    [ListItem(Paragraph(rl_inline(b), styles["BulletBody"])) for b in bullets],
                    bulletType="bullet",
                    leftIndent=12,
                    spaceAfter=6,
                )
            )
            bullets = []
        if numbered:
            story.append(
                ListFlowable(
                    [ListItem(Paragraph(rl_inline(b), styles["BulletBody"])) for b in numbered],
                    bulletType="1",
                    leftIndent=14,
                    spaceAfter=6,
                )
            )
            numbered = []

    def parse_table(start: int) -> int:
        rows: list[list[str]] = []
        j = start
        while j < len(lines) and lines[j].strip().startswith("|"):
            cells = [c.strip() for c in lines[j].strip().strip("|").split("|")]
            rows.append(cells)
            j += 1
        if len(rows) >= 2 and all(re.fullmatch(r":?-{3,}:?", c.replace(" ", "")) for c in rows[1]):
            header, data = rows[0], rows[2:]
        else:
            header, data = rows[0], rows[1:]
        col_count = len(header)
        usable = 178 * mm
        col_w = usable / col_count
        formatted = [[Paragraph(rl_inline(c), styles["CellHead"]) for c in header]]
        for row in data:
            while len(row) < col_count:
                row.append("")
            formatted.append([Paragraph(rl_inline(c), styles["Cell"]) for c in row[:col_count]])
        table = Table(formatted, colWidths=[col_w] * col_count, repeatRows=1)
        table.setStyle(
            TableStyle(
                [
                    ("BACKGROUND", (0, 0), (-1, 0), navy),
                    ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
                    ("BACKGROUND", (0, 1), (-1, -1), colors.white),
                    ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, stripe]),
                    ("VALIGN", (0, 0), (-1, -1), "TOP"),
                    ("LEFTPADDING", (0, 0), (-1, -1), 4),
                    ("RIGHTPADDING", (0, 0), (-1, -1), 4),
                    ("TOPPADDING", (0, 0), (-1, -1), 4),
                    ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
                    ("GRID", (0, 0), (-1, -1), 0.3, rule),
                    ("FONTNAME", (0, 0), (-1, 0), "Times-Bold"),
                ]
            )
        )
        story.append(KeepTogether([table, Spacer(1, 4 * mm)]))
        return j

    while i < len(lines):
        stripped = lines[i].strip()

        if stripped.startswith("|"):
            flush_para()
            flush_lists()
            i = parse_table(i)
            continue

        if stripped == "---":
            flush_para()
            flush_lists()
            story.append(HRFlowable(width="100%", thickness=0.6, color=rule, spaceAfter=8))
            i += 1
            continue

        heading = re.match(r"^(#{1,3})\s+(.*)$", stripped)
        if heading:
            flush_para()
            flush_lists()
            level = len(heading.group(1))
            text = rl_inline(heading.group(2))
            if level == 1:
                story.append(Paragraph(text, styles["CoverH1"]))
                story.append(HRFlowable(width="100%", thickness=3, color=amber, spaceAfter=10))
            elif level == 2:
                story.append(Paragraph(text, styles["H2Navy"]))
            else:
                story.append(Paragraph(text, styles["H3Navy"]))
            i += 1
            continue

        bullet = re.match(r"^[-*]\s+(.*)$", stripped)
        if bullet:
            flush_para()
            if numbered:
                flush_lists()
            bullets.append(bullet.group(1))
            i += 1
            continue

        numbered_m = re.match(r"^\d+\.\s+(.*)$", stripped)
        if numbered_m:
            flush_para()
            if bullets:
                flush_lists()
            numbered.append(numbered_m.group(1))
            i += 1
            continue

        if stripped == "":
            flush_para()
            flush_lists()
            i += 1
            continue

        flush_lists()
        para.append(stripped)
        i += 1

    flush_para()
    flush_lists()

    pdf_path.parent.mkdir(parents=True, exist_ok=True)
    doc = SimpleDocTemplate(
        str(pdf_path),
        pagesize=A4,
        leftMargin=16 * mm,
        rightMargin=16 * mm,
        topMargin=18 * mm,
        bottomMargin=18 * mm,
        title="BAXU1133 Phishing Awareness Report",
        author="BAXU1133 project team",
        subject="Cybersecurity awareness campaign — procurement, finance, admin",
    )
    doc.build(story, onFirstPage=on_page, onLaterPages=on_page)


def build(md_path: Path, pdf_path: Path, engine: str) -> str:
    md = read_markdown(md_path)
    pdf_path.parent.mkdir(parents=True, exist_ok=True)
    used = engine

    if engine == "auto":
        try:
            build_with_weasyprint(markdown_to_html(md), pdf_path)
            return "weasyprint"
        except Exception:
            build_with_reportlab(md, pdf_path)
            return "reportlab"
    if engine == "weasyprint":
        build_with_weasyprint(markdown_to_html(md), pdf_path)
        return "weasyprint"
    if engine == "reportlab":
        build_with_reportlab(md, pdf_path)
        return "reportlab"
    raise ValueError(f"Unknown engine: {engine}")


def main() -> int:
    parser = argparse.ArgumentParser(description="Convert the BAXU1133 markdown report to PDF.")
    parser.add_argument("--input", type=Path, default=DEFAULT_MD)
    parser.add_argument("--output", type=Path, default=DEFAULT_PDF)
    parser.add_argument(
        "--engine",
        choices=("auto", "weasyprint", "reportlab"),
        default="auto",
        help="auto tries WeasyPrint first, then ReportLab",
    )
    args = parser.parse_args()
    try:
        used = build(args.input, args.output, args.engine)
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1
    print(f"Wrote {args.output} using {used}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
