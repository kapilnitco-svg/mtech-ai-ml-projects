"""Download and unpack the UCI SMS Spam Collection dataset."""
from pathlib import Path
from zipfile import ZipFile
from io import BytesIO
import requests

URL = "https://archive.ics.uci.edu/static/public/228/sms+spam+collection.zip"


def main():
    target = Path("data")
    target.mkdir(exist_ok=True)
    response = requests.get(URL, timeout=60)
    response.raise_for_status()
    with ZipFile(BytesIO(response.content)) as archive:
        member = next((n for n in archive.namelist() if n.endswith("SMSSpamCollection")), None)
        if member is None:
            raise RuntimeError("SMSSpamCollection file was not found in the archive")
        (target / "SMSSpamCollection").write_bytes(archive.read(member))
    print("Dataset saved to data/SMSSpamCollection")
    print("Check the UCI dataset terms before reuse or redistribution.")


if __name__ == "__main__":
    main()
