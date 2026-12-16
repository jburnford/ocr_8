#!/usr/bin/env python3
"""Build the ocr_8 tree from the Philosophical Transactions olmOCR database.

Usage: python3 build_olmocr_db_release.py jstor_metadata.db REPO_DIR

The database holds JSTOR's bibliographic metadata (table `documents`) and olmOCR's output for each
article (table `ocr`: full_text, and full_json = olmOCR's Dolma record, whose
attributes.pdf_page_numbers gives [start, end, page] character offsets for every PDF page).

Writes, for every article with OCR:
  REPO_DIR/text/<id>/<id>.md            the text with page markers: a line "N" + 40 dashes opens PDF
                                        page N (0-based; page 0 has none), as in the Chandra repositories
  REPO_DIR/text/<id>/<id>_olmocr.json   olmOCR's record unchanged, except that the local source path is removed
and REPO_DIR/manifest/volumes.tsv.
"""
import csv, json, sqlite3, sys
from pathlib import Path

db, repo = sys.argv[1], Path(sys.argv[2])
c = sqlite3.connect(f"file:{db}?mode=ro", uri=True)
COLS = ["volume_id", "title", "date", "contributor", "source_url", "repository", "group", "journal_volume",
        "issue", "page_start", "page_end", "jstor_doi", "pages", "md_bytes", "ocr_engine", "ocr_config",
        "ocr_dates", "licence", "text_path"]
q = """select d.identifier, d.title, d.creators_string, d.journal_title, d.published_date, d.year, d.volume,
              d.issue, d.page_start, d.page_end, d.ithaka_doi, o.full_text, o.full_json, o.page_count,
              o.olmocr_version, o.processed_date
       from documents d join ocr o on o.document_id = d.id order by d.year, d.identifier"""


def with_markers(text, spans):
    out, pos = [], 0
    for s, e, p in sorted(spans, key=lambda x: x[2]):
        if p <= 1:
            continue
        if e > s and s > pos:
            out.append(text[pos:s])
            pos = s
        if out and not out[-1].endswith("\n"):
            out.append("\n")
        out.append(f"{p - 1}{'-' * 40}\n")
    out.append(text[pos:])
    return "".join(out)


rows = []
for (vid, title, authors, journal, pdate, year, vol, issue, p0, p1, doi, text, fj, npages, ver, pdate_ocr) in c.execute(q):
    rec = json.loads(fj)
    rec.get("metadata", {}).pop("Source-File", None)
    out = repo / "text" / vid
    out.mkdir(parents=True, exist_ok=True)
    md = out / f"{vid}.md"
    md.write_text(with_markers(text or "", rec.get("attributes", {}).get("pdf_page_numbers", [])) + "\n")
    (out / f"{vid}_olmocr.json").write_text(json.dumps(rec, ensure_ascii=False) + "\n")
    rows.append({
        "volume_id": vid, "title": title or "", "date": str(year or ""), "contributor": authors or "",
        "source_url": f"https://archive.org/details/{vid}",
        "repository": "archive.org (JSTOR Early Journal Content)", "group": journal or "",
        "journal_volume": vol or "", "issue": issue or "", "page_start": p0 or "", "page_end": p1 or "",
        "jstor_doi": doi or "", "pages": npages or 0, "md_bytes": md.stat().st_size,
        "ocr_engine": f"olmOCR {ver} (allenai/olmOCR)", "ocr_config": "olmocr pipeline, default settings",
        "ocr_dates": pdate_ocr or "", "licence": "CC0-1.0", "text_path": f"text/{vid}/{vid}.md",
    })

(repo / "manifest").mkdir(exist_ok=True)
with open(repo / "manifest" / "volumes.tsv", "w", newline="") as f:
    w = csv.DictWriter(f, COLS, delimiter="\t", lineterminator="\n")
    w.writeheader()
    w.writerows(rows)
print(len(rows), "articles,", sum(r["pages"] for r in rows), "pages,",
      round(sum(r["md_bytes"] for r in rows) / 1e6), "MB of text")
