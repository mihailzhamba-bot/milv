#!/usr/bin/env python3
"""Convert markdown report to PDF via HTML + Chrome headless."""
import sys
import subprocess
import shutil
from pathlib import Path
import markdown

HERE = Path(__file__).parent
MD_FILE = HERE / "АНАЛИТИЧЕСКИЙ_ДОКЛАД_01.07.2026.md"
HTML_FILE = HERE / "АНАЛИТИЧЕСКИЙ_ДОКЛАД_01.07.2026.html"
PDF_FILE = HERE / "АНАЛИТИЧЕСКИЙ_01.07.2026.pdf"

# CSS tuned for print: A4, generous margins, readable fonts, table borders
CSS = """
@page { size: A4; margin: 18mm 16mm; }
* { box-sizing: border-box; }
body {
  font-family: -apple-system, "Helvetica Neue", "SF Pro Text", "Arial", sans-serif;
  font-size: 10.5pt;
  line-height: 1.45;
  color: #1d1d1f;
  max-width: 100%;
}
h1 { font-size: 20pt; color: #003a70; border-bottom: 3px solid #003a70; padding-bottom: 8px; margin-top: 0; }
h2 { font-size: 15pt; color: #003a70; border-bottom: 1px solid #c9d4e0; padding-bottom: 4px; margin-top: 22px; page-break-after: avoid; }
h3 { font-size: 12pt; color: #1d1d1f; margin-top: 18px; page-break-after: avoid; }
h4 { font-size: 11pt; color: #444; margin-top: 14px; page-break-after: avoid; }
p { margin: 6px 0; }
strong { color: #003a70; }
em { color: #444; }
a { color: #0066cc; text-decoration: none; }
code, pre {
  font-family: "SF Mono", "Menlo", "Consolas", monospace;
  background: #f5f5f7;
  font-size: 9pt;
}
code { padding: 1px 4px; border-radius: 3px; }
pre { padding: 8px 12px; border-radius: 5px; overflow-x: auto; }
table {
  border-collapse: collapse;
  width: 100%;
  margin: 10px 0;
  font-size: 9.5pt;
  page-break-inside: avoid;
}
th, td {
  border: 1px solid #c9d4e0;
  padding: 5px 8px;
  text-align: left;
  vertical-align: top;
}
th { background: #003a70; color: white; font-weight: 600; }
tr:nth-child(even) td { background: #f5f8fb; }
hr { border: none; border-top: 1px solid #c9d4e0; margin: 18px 0; }
ul, ol { margin: 6px 0; padding-left: 22px; }
li { margin: 2px 0; }
blockquote {
  border-left: 3px solid #003a70;
  padding: 4px 12px;
  background: #f5f8fb;
  color: #555;
  margin: 8px 0;
}
/* Page break helpers */
h1, h2 { page-break-after: avoid; }
table, pre { page-break-inside: avoid; }
"""

def main():
    md_text = MD_FILE.read_text(encoding="utf-8")
    # convert markdown -> HTML with tables, fenced code
    html_body = markdown.markdown(
        md_text,
        extensions=["tables", "fenced_code", "sane_lists", "toc"]
    )
    full_html = f"""<!doctype html>
<html lang="ru">
<head>
<meta charset="utf-8">
<title>Аналитический доклад — YM просадка — 1st-original — 01.07.2026</title>
<style>{CSS}</style>
</head>
<body>
{html_body}
</body>
</html>"""
    HTML_FILE.write_text(full_html, encoding="utf-8")
    print(f"[ok] HTML written: {HTML_FILE.name} ({HTML_FILE.stat().st_size/1024:.1f} KB)")

    # Chrome headless -> PDF
    chrome_path = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
    if not Path(chrome_path).exists():
        chrome_path = shutil.which("google-chrome") or shutil.which("chrome")
    if not chrome_path:
        print("[err] Chrome not found", file=sys.stderr)
        sys.exit(1)

    cmd = [
        chrome_path,
        "--headless=new",
        "--disable-gpu",
        "--no-pdf-header-footer",
        "--print-to-pdf=" + str(PDF_FILE),
        "--no-margins",
        "file://" + str(HTML_file) if False else "file://" + str(HTML_FILE),
    ]
    # remove the dead branch
    cmd = [
        chrome_path,
        "--headless=new",
        "--disable-gpu",
        "--no-pdf-header-footer",
        "--print-to-pdf=" + str(PDF_FILE),
        "file://" + str(HTML_FILE),
    ]
    print(f"[run] chrome headless...")
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=60)
    if r.returncode != 0:
        print(f"[err] chrome failed: {r.stderr}", file=sys.stderr)
        sys.exit(1)
    if not PDF_FILE.exists():
        print(f"[err] PDF not created. chrome stderr: {r.stderr}", file=sys.stderr)
        sys.exit(1)
    print(f"[ok] PDF written: {PDF_FILE.name} ({PDF_FILE.stat().st_size/1024:.1f} KB)")

if __name__ == "__main__":
    main()
