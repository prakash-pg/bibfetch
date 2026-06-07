"""Command-line interface for bibfetch."""

import argparse
import sys
from bibfetch.fetcher import fetch_metadata
from bibfetch.formatter import to_bibtex
from bibfetch import storage


def cmd_add(args):
    print(f"Fetching DOI: {args.doi} ...")
    try:
        data = fetch_metadata(args.doi)
    except ValueError as e:
        print(f"Error: {e}")
        sys.exit(1)

    citekey, bibtex = to_bibtex(data)
    title = data.get("title", ["Untitled"])[0]
    added = storage.add_entry(citekey, bibtex, args.doi, title)

    if not added:
        print(f"Already in library: [{citekey}] {title}")
    else:
        print(f"Added: [{citekey}] {title}")
        print()
        print(bibtex)


def cmd_list(args):
    entries = storage.list_entries()
    if not entries:
        print("Library is empty. Use 'bibfetch add <DOI>' to add a citation.")
        return
    print(f"{'Citekey':<30} {'DOI':<30} Title")
    print("-" * 90)
    for e in entries:
        print(f"{e['citekey']:<30} {e['doi']:<30} {e['title'][:40]}")


def cmd_export(args):
    bib_content = storage.export_bib()
    if not bib_content:
        print("Library is empty.")
        return
    if args.output:
        with open(args.output, "w") as f:
            f.write(bib_content)
        print(f"Exported to {args.output}")
    else:
        print(bib_content)


def cmd_remove(args):
    removed = storage.remove_entry(args.citekey)
    if removed:
        print(f"Removed: {args.citekey}")
    else:
        print(f"Not found: {args.citekey}")


def main():
    parser = argparse.ArgumentParser(
        prog="bibfetch",
        description="Fetch and manage BibTeX citations by DOI."
    )
    sub = parser.add_subparsers(dest="command", required=True)

    p_add = sub.add_parser("add", help="Fetch a citation by DOI and add to library")
    p_add.add_argument("doi", help="The DOI to fetch (e.g. 10.1000/xyz123)")
    p_add.set_defaults(func=cmd_add)

    p_list = sub.add_parser("list", help="List all saved citations")
    p_list.set_defaults(func=cmd_list)

    p_export = sub.add_parser("export", help="Export library as a .bib file")
    p_export.add_argument("-o", "--output", help="Output file path (default: stdout)")
    p_export.set_defaults(func=cmd_export)

    p_remove = sub.add_parser("remove", help="Remove a citation by citekey")
    p_remove.add_argument("citekey", help="The citekey to remove")
    p_remove.set_defaults(func=cmd_remove)

    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
