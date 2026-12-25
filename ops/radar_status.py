"""Publish a minimal read-only V5/Legacy scanner status for the RADAR page."""

import json
import os
from datetime import datetime, timezone
from pathlib import Path

SOURCES = {
    name: Path(f"/opt/radar/current/RADAR/market_data_hub/production/{name}/status.json")
    for name in ("v5", "legacy")
}
OUTPUT = Path("/var/www/alxclab/radar-scanners.json")


def public_status(path: Path) -> dict:
    try:
        source = json.loads(path.read_text(encoding="utf-8"))
        updated = datetime.fromisoformat(source["at"])
        age = (datetime.now(timezone.utc) - updated).total_seconds()
        return {
            "status": source.get("status", "UNKNOWN") if 0 <= age < 180 else "STALE",
            "at": source["at"],
            "rounds": source.get("rounds"),
        }
    except (OSError, ValueError, KeyError, TypeError):
        return {"status": "UNAVAILABLE", "at": None, "rounds": None}


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    payload = {
        "updated_at": datetime.now(timezone.utc).isoformat(),
        "scanners": {name: public_status(path) for name, path in SOURCES.items()},
    }
    temporary = OUTPUT.with_suffix(".tmp")
    temporary.write_text(json.dumps(payload, separators=(",", ":")), encoding="utf-8")
    os.chmod(temporary, 0o644)
    os.replace(temporary, OUTPUT)


if __name__ == "__main__":
    main()
