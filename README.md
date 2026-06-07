# bibfetch

A command-line tool to fetch, manage, and export BibTeX citations by DOI.

Paste a DOI → get clean BibTeX instantly. All citations saved locally and exportable as a `.bib` file for LaTeX.

## Installation

```bash
git clone https://github.com/prakash-pg/bibfetch.git
cd bibfetch
pip install -e .
```

## Usage

```bash
# Add a citation by DOI
bibfetch add 10.1088/2631-8695/ae6c97

# List all saved citations
bibfetch list

# Export entire library as a .bib file
bibfetch export -o references.bib

# Remove a citation by its citekey
bibfetch remove perumal2026deepfake
```

## How it works

- Fetches metadata from the [CrossRef public API](https://api.crossref.org) (free, no API key needed)
- Converts to BibTeX format automatically
- Stores citations in `~/.bibfetch/library.json`

## Requirements

- Python 3.10+
- `requests`
