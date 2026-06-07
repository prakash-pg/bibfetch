"""Persists the citation library as a local JSON file."""

import json
import pathlib

DEFAULT_LIBRARY = pathlib.Path.home() / ".bibfetch" / "library.json"


def _load(path: pathlib.Path) -> dict:
    if not path.exists():
        return {}
    return json.loads(path.read_text())


def _save(library: dict, path: pathlib.Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(library, indent=2))


def add_entry(citekey: str, bibtex: str, doi: str, title: str,
              path: pathlib.Path = DEFAULT_LIBRARY) -> bool:
    """Add entry to library. Returns False if citekey already exists."""
    library = _load(path)
    if citekey in library:
        return False
    library[citekey] = {"bibtex": bibtex, "doi": doi, "title": title}
    _save(library, path)
    return True


def list_entries(path: pathlib.Path = DEFAULT_LIBRARY) -> list[dict]:
    library = _load(path)
    return [{"citekey": k, "title": v["title"], "doi": v["doi"]}
            for k, v in library.items()]


def export_bib(path: pathlib.Path = DEFAULT_LIBRARY) -> str:
    """Return all entries as a single .bib file string."""
    library = _load(path)
    return "\n\n".join(v["bibtex"] for v in library.values())


def remove_entry(citekey: str, path: pathlib.Path = DEFAULT_LIBRARY) -> bool:
    """Remove an entry by citekey. Returns False if not found."""
    library = _load(path)
    if citekey not in library:
        return False
    del library[citekey]
    _save(library, path)
    return True
