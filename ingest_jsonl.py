import json
from pathlib import Path

import requests

API_URL = "http://localhost:5000/api/runs/ingest"


def main():
    candidates = [Path("gd_elimination_log.jsonl"), Path("gd_elimination_log.json")]
    log_file = next((p for p in candidates if p.exists()), None)
    if log_file is None:
        raise FileNotFoundError("Expected gd_elimination_log.jsonl or gd_elimination_log.json")

    if log_file.suffix == ".jsonl":
        events = []
        for line in log_file.read_text(encoding="utf-8").splitlines():
            if line.strip():
                events.append(json.loads(line))
        payload = events
    else:
        payload = json.loads(log_file.read_text(encoding="utf-8"))

    res = requests.post(API_URL, json=payload, timeout=8)
    res.raise_for_status()
    inserted = int(res.json().get("inserted", 0))

    print(f"Inserted rows: {inserted}")


if __name__ == "__main__":
    main()
