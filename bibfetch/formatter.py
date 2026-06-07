"""Converts CrossRef metadata dict into a BibTeX string."""


def _get_authors(data: dict) -> str:
    authors = data.get("author", [])
    parts = []
    for a in authors:
        family = a.get("family", "")
        given = a.get("given", "")
        parts.append(f"{family}, {given}" if given else family)
    return " and ".join(parts)


def _get_year(data: dict) -> str:
    for field in ("published-print", "published-online", "issued"):
        date_parts = data.get(field, {}).get("date-parts", [[]])
        if date_parts and date_parts[0]:
            return str(date_parts[0][0])
    return "Unknown"


def _make_citekey(data: dict, year: str) -> str:
    authors = data.get("author", [])
    first_family = authors[0].get("family", "anon") if authors else "anon"
    first_family = first_family.lower().replace(" ", "")
    title_words = data.get("title", ["untitled"])[0].split()
    first_word = title_words[0].lower() if title_words else "untitled"
    return f"{first_family}{year}{first_word}"


def to_bibtex(data: dict) -> tuple[str, str]:
    """Return (citekey, bibtex_string) for the given CrossRef metadata."""
    doi = data.get("DOI", "")
    title = data.get("title", ["Untitled"])[0]
    authors = _get_authors(data)
    year = _get_year(data)
    citekey = _make_citekey(data, year)
    entry_type = data.get("type", "article")

    # Map CrossRef types to BibTeX entry types
    type_map = {
        "journal-article": "article",
        "proceedings-article": "inproceedings",
        "book-chapter": "incollection",
        "book": "book",
        "posted-content": "misc",
        "dataset": "misc",
    }
    bibtex_type = type_map.get(entry_type, "misc")

    journal = data.get("container-title", [""])[0]
    volume = data.get("volume", "")
    issue = data.get("issue", "")
    pages = data.get("page", "")
    publisher = data.get("publisher", "")

    lines = [f"@{bibtex_type}{{{citekey},"]
    lines.append(f"  title     = {{{title}}},")
    lines.append(f"  author    = {{{authors}}},")
    lines.append(f"  year      = {{{year}}},")
    if journal:
        lines.append(f"  journal   = {{{journal}}},")
    if volume:
        lines.append(f"  volume    = {{{volume}}},")
    if issue:
        lines.append(f"  number    = {{{issue}}},")
    if pages:
        lines.append(f"  pages     = {{{pages}}},")
    if publisher:
        lines.append(f"  publisher = {{{publisher}}},")
    if doi:
        lines.append(f"  doi       = {{{doi}}},")
    lines.append("}")

    return citekey, "\n".join(lines)
