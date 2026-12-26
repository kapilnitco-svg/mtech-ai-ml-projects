"""Inspect a small REHAB26 annotation file without downloading video archives."""
import csv
import json
from pathlib import Path
from urllib.parse import urlparse
from urllib.request import urlopen

URL = "https://zenodo.org/api/records/23018128/files/Segmentation.csv/content"


def main():
    parsed = urlparse(URL)
    if parsed.scheme != "https" or parsed.hostname != "zenodo.org":
        raise SystemExit("Dataset URL must use HTTPS and the approved zenodo.org host")
    # nosec B310: URL is a fixed, allowlisted HTTPS Zenodo endpoint; no user input is accepted.
    with urlopen(URL, timeout=60) as response:
        raw = response.read().decode("utf-8-sig")
    # REHAB26 Segmentation.csv is semicolon-delimited, not comma-delimited.
    rows = list(csv.DictReader(raw.splitlines(), delimiter=";"))
    if not rows:
        raise SystemExit("REHAB26 Segmentation.csv was empty or could not be parsed")

    result = {
        "dataset": "REHAB26-ViewAngles",
        "record": "https://zenodo.org/records/23018128",
        "annotation_rows": len(rows),
        "columns": list(rows[0].keys()),
        "sample_row": rows[0],
        "note": (
            "Metadata-only inspection. No videos or joint-sequence archives are downloaded. "
            "Dataset is licensed for academic/non-profit and non-commercial research use."
        ),
    }
    output = Path("artifacts/rehab26_metadata.json")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(result, indent=2), encoding="utf-8")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
