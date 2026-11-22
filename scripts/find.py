"""Find every page whose text contains a string (case-insensitive).

Usage: uv run python scripts/find.py "96,221"
"""

import sys

from findocai.ingest import PARSERS, load_manifest

needle = sys.argv[1].lower()  # lowercase

for doc in load_manifest():
    parse = PARSERS[doc["page_method"]]
    for page in parse(doc["local_path"]):
        text = page["text"]
        position = text.lower().find(needle)  #index of first match, or -1
        if position != -1:
            # Show 60 characters either side of the match, on one line.
            start = max(0, position - 60)  #max() stops it going below 0
            snippet = text[start : position + len(needle) + 60].replace("\n", " ")
            print(f"{doc['doc_key']:18} p{page['page']:<3} ...{snippet}...")