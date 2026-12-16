# ocr_8: raw OCR text

Machine-read text (olmOCR) of the *Philosophical Transactions of the Royal Society*, 1665–1869: 8,121 articles,
106,829 pages, read from the PDFs of JSTOR's Early Journal Content on the Internet Archive (collection
[`jstor_ejc`](https://archive.org/details/jstor_ejc)). Article metadata (titles, authors, volume, issue, pages,
JSTOR DOI) comes from JSTOR. Seven of JSTOR's 8,128 items have no OCR.

| Journal title in JSTOR | Articles |
|---|---|
| Philosophical Transactions (1665–1678) | 919 |
| Philosophical Transactions (1683–1775) | 4,392 |
| Philosophical Transactions of the Royal Society of London (1776–1869) | 2,810 |

This is raw OCR, uncorrected, as the model produced it. It is a data repository: research projects cite and display
passages from these files. The landing page for all the OCR repositories is [jimclifford.ca/ocr](https://jimclifford.ca/ocr/);
the browsable edition is [philosophical-transactions-ocr-1665-1869](https://github.com/jburnford/philosophical-transactions-ocr-1665-1869).

## Layout

| Path | What |
|---|---|
| `manifest/volumes.tsv` | One row per article: archive.org identifier, title, year, authors (`contributor`), journal (`group`), volume, issue, printed pages, JSTOR DOI, PDF pages, OCR version and date, licence, and the path of its text |
| `text/<id>/<id>.md` | The article as one Markdown file |
| `text/<id>/<id>_olmocr.json` | olmOCR's record for the article: the text, and per PDF page its character offsets, language, rotation and table/diagram flags |
| `scripts/build_olmocr_db_release.py` | Builds this tree from the project database |

**Page markers.** A line of the form `3------…` opens PDF page 3 (pages count from 0; page 0 has no marker).
The markers are placed from olmOCR's page offsets; removing them gives olmOCR's text exactly. The first page of
each PDF is JSTOR's cover sheet; many articles start partway down a printed page shared with the one before.

## Citing a passage

Cite the article by volume and printed page as usual, and point to the OCR text at a fixed commit, so that line
numbers never move:

    https://raw.githubusercontent.com/jburnford/ocr_8/<commit>/text/<id>/<id>.md

## OCR

olmOCR 0.3.4 (Allen Institute for AI, `allenai/olmOCR`), default pipeline, January 2026, on H100 GPUs of the Nibi
cluster (Digital Research Alliance of Canada). Known limits: tables and mathematical notation are approximate;
long-s and old letterforms are usually, not always, normalised; figures are not included.

## Licences

- **CC0 1.0**: the OCR text is dedicated to the public domain under [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/).
  The articles are out of copyright; JSTOR released its Early Journal Content for free use by anyone.

## Contact

Jim Clifford, HGIS Lab, University of Saskatchewan.
