# FIAF Moving Image Cataloguing Manual

[![License: CC BY-NC 4.0](https://img.shields.io/badge/License-CC%20BY--NC%204.0-lightgrey.svg)](https://creativecommons.org/licenses/by-nc/4.0/)

A static site build of the [FIAF Moving Image Cataloguing Manual](https://www.fiafnet.org/pages/E-Resources/Cataloguing-Manual.html), published at:
https://fiaf.github.io/fiaf-cataloguing-manual

---

## Site setup

The site is built with [MkDocs](https://www.mkdocs.org/) using the [Material theme](https://squidfunk.github.io/mkdocs-material/).

### Directory structure

```
fiaf-cataloguing-manual/
├── markdown/              ← master content — one index.md per section/subsection
│   ├── preliminary/
│   ├── works/
│   ├── variants/
│   ├── manifestations/
│   ├── items/
│   ├── boundaries/
│   ├── titles/
│   ├── aggregates/
│   ├── agents/
│   ├── events/
│   ├── other-relationships/
│   ├── appendices/
│   │   ├── cataloguers-notes/
│   │   ├── element-comparison/
│   │   ├── rights/
│   │   ├── record-examples/
│   │   ├── bibliography/
│   │   └── element-list/
│   ├── assets/            ← CSS, logo, favicon
│   └── diagrams/          ← diagram images
├── overrides/
│   └── partials/          ← MkDocs Material theme overrides
├── mkdocs.yml             ← site configuration and navigation
├── compose.yml            ← Docker Compose setup for local preview
└── SYNTAX.md              ← Markdown syntax guide for contributors
```

Each chapter index is `{chapter}/index.md`; subsections are `{chapter}/{slug}/index.md`.

### Local preview

With Docker:

```sh
docker compose up
```

Without Docker (Python 3.12 recommended):

```sh
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt 
mkdocs serve
```

The site is served at `http://localhost:8000`. 

### PDF edition

A print edition (168 × 240 mm, the trim size of the 2016 book; A4 with `--paper a4`) is generated from the built site:

```sh
pip install -r pdf/requirements.txt   # WeasyPrint needs Pango: brew install pango / apt install libpango-1.0-0
python pdf/build_pdf.py               # writes pdf/out/fiaf-cataloguing-manual.pdf
```

Or with Docker: `docker compose run --rm pdf`.

Chrome or Chromium renders the SVG diagrams for the PDF edition, preserving vector shapes and searchable labels. Install the browser locally or pass its path with `--chromium PATH`. The build caches the rendered diagrams in `pdf/.cache/` so subsequent builds only render changed diagrams. Layout and typography live in `pdf/print.css`. On GitHub, open Actions → **pdf** → Run workflow on `develop` to build the PDF on demand. The PDF is attached to the run under Artifacts.

### Deployment

On every push to the `develop` branch, GitHub Actions builds the site and syncs it to a [Scaleway Object Storage](https://www.scaleway.com/en/object-storage/) bucket in the Paris region using the AWS CLI.

The workflow requires two repository secrets:

| Secret | Description |
| --- | --- |
| `SCW_ACCESS_KEY_ID` | Scaleway API access key ID |
| `SCW_SECRET_ACCESS_KEY` | Scaleway API secret key |

### Editorial workflow

- Work on feature branches, PR to `develop`
- Edit Markdown files directly in `markdown/`
- Navigation changes require updating `mkdocs.yml`
- Issues are tracked at https://github.com/FIAF/fiaf-cataloguing-manual/issues
