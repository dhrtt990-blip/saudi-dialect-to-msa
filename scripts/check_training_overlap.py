"""Re-check that no golden-test text is in the training files, in two independent ways.

The training and validation files are not in this repository; `src.data_prep` builds them from the corpus.
Rebuild them first (commands in docs/DATASET_CARD.md, "Recorded split"), then run

    python scripts/check_training_overlap.py --golden data/golden_v3_r2.jsonl \
        --files data/processed_v3_r1/train.jsonl data/processed_v3_r1/val.jsonl

Two results are printed as one JSON object:

1. what the project's own filter (`GoldenIndex` in src/data_prep.py) finds in the written rows;
2. a second check that shares no code with that filter: its own text normalisation, then exact copies and
   containment (each also with all spaces removed), and character 5-gram similarity against the `source`
   and `reference` of every golden row.

No training or golden text is printed. The exit status is 1 if either check finds a row.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from src.data_prep import GoldenIndex  # noqa: E402

NEAR_DUPLICATE = 0.8   # shared 5-grams / all 5-grams of the two texts
SHARED_CONTENT = 0.6   # shared 5-grams / 5-grams of the shorter text
MIN_CONTAINED_CHARS = 12
GOLDEN_SIDES = ("source", "reference")
# Written here on purpose and not imported from src/common.py, so that the second check is independent.
_LETTERS = {0x623: 0x627, 0x625: 0x627, 0x622: 0x627, 0x671: 0x627, 0x649: 0x64A, 0x629: 0x647}
_LETTERS.update({0x660 + digit: 0x30 + digit for digit in range(10)})
_NOT_WORD = re.compile(r"[^\w]+")


def sha256_of(path: str | Path) -> str:
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def read_rows(path: str | Path) -> list[dict]:
    with open(path, encoding="utf-8") as handle:
        return [json.loads(line) for line in handle if line.strip()]


def normalise(text: str) -> str:
    """Drop marks, tatweel and format characters, unify letter variants and digits, keep words only."""
    text = unicodedata.normalize("NFKC", text)
    text = "".join(ch for ch in text if unicodedata.category(ch) not in ("Mn", "Cf") and ch != "ـ")
    return " ".join(_NOT_WORD.sub(" ", text.translate(_LETTERS)).replace("_", " ").split()).lower()


def grams(text: str, size: int = 5) -> frozenset[str]:
    return frozenset(text[i:i + size] for i in range(max(1, len(text) - size + 1)))


def row_texts(row: dict) -> tuple[str, str]:
    """The message and the answer of one training row (chat format: system, user, assistant)."""
    return row["messages"][1]["content"], row["messages"][2]["content"]


def project_filter_hits(golden: list[dict], rows: list[dict]) -> int:
    index = GoldenIndex(golden, NEAR_DUPLICATE, SHARED_CONTENT)
    return sum(1 for row in rows if any(index.match(text) for text in row_texts(row)))


def independent_check(golden: list[dict], rows: list[dict]) -> dict:
    """Rows flagged by each test, and the highest similarity seen on any row."""
    texts = [normalise(item[side]) for item in golden for side in GOLDEN_SIDES]
    targets = [(text, text.replace(" ", ""), grams(text)) for text in texts]
    exact = set(texts) | {squeezed for _, squeezed, _ in targets}
    flagged = {"exact": 0, "contained": 0, "near_duplicate": 0, "shared_content": 0}
    max_jaccard = max_coverage = 0.0
    for row in rows:
        found = set()
        for text in map(normalise, row_texts(row)):
            own, squeezed = grams(text), text.replace(" ", "")
            if text in exact or squeezed in exact:
                found.add("exact")
            for target, target_squeezed, target_grams in targets:
                for one, other in ((text, target), (squeezed, target_squeezed)):
                    if min(len(one), len(other)) >= MIN_CONTAINED_CHARS and (one in other or other in one):
                        found.add("contained")
                shared = len(own & target_grams)
                jaccard = shared / (len(own) + len(target_grams) - shared)
                coverage = shared / min(len(own), len(target_grams))
                max_jaccard, max_coverage = max(max_jaccard, jaccard), max(max_coverage, coverage)
                if jaccard >= NEAR_DUPLICATE:
                    found.add("near_duplicate")
                if coverage >= SHARED_CONTENT:
                    found.add("shared_content")
        for name in found:
            flagged[name] += 1
    return {"rows_flagged": flagged, "max_jaccard": round(max_jaccard, 3), "max_coverage": round(max_coverage, 3)}


def check(golden_path: str | Path, files: list[str]) -> dict:
    golden = read_rows(golden_path)
    rows = [row for path in files for row in read_rows(path)]
    return {
        "golden_sha256": sha256_of(golden_path),
        "golden_rows": len(golden),
        "files_sha256": {Path(path).name: sha256_of(path) for path in files},
        "training_rows": len(rows),
        "thresholds": {"near_duplicate": NEAR_DUPLICATE, "shared_content": SHARED_CONTENT,
                       "min_contained_chars": MIN_CONTAINED_CHARS},
        "project_filter_hits": project_filter_hits(golden, rows),
        "independent_check": independent_check(golden, rows),
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Re-check the training files against the golden test.")
    parser.add_argument("--golden", default="data/golden_v3_r2.jsonl")
    parser.add_argument("--files", nargs="+", required=True, help="the written train.jsonl and val.jsonl")
    args = parser.parse_args(argv)
    result = check(args.golden, args.files)
    print(json.dumps(result, ensure_ascii=False, indent=1, sort_keys=True))
    clean = result["project_filter_hits"] == 0 and not any(result["independent_check"]["rows_flagged"].values())
    return 0 if clean else 1


if __name__ == "__main__":
    raise SystemExit(main())
