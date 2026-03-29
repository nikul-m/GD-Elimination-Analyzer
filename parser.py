from typing import Any, Dict, List, Union

import pandas as pd


def parse_run_payload(payload: Union[Dict[str, Any], List[Dict[str, Any]]]) -> pd.DataFrame:
    if isinstance(payload, list):
        payload = {"events": payload}
    if not isinstance(payload, dict):
        raise ValueError("Payload must be an object or array of events")

    level_id = payload.get("level_id")
    timestamp = payload.get("timestamp")
    events = payload.get("events", [])
    if not events and "x_position" in payload:
        events = [payload]

    if not isinstance(events, list) or not events:
        raise ValueError("Payload must include a non-empty events array")

    df = pd.DataFrame(events)
    required = {"x_position", "game_mode", "attempt"}
    missing = required - set(df.columns)
    if missing:
        raise ValueError(f"Missing event keys: {sorted(missing)}")

    if level_id is not None:
        df["level_id"] = int(level_id)
    elif "level_id" not in df.columns:
        raise ValueError("Each event must include level_id when payload level_id is missing")

    if timestamp is not None:
        df["timestamp"] = str(timestamp)
    elif "timestamp" not in df.columns:
        raise ValueError("Each event must include timestamp when payload timestamp is missing")
    df["x_position"] = pd.to_numeric(df["x_position"], errors="coerce")
    df["attempt"] = pd.to_numeric(df["attempt"], errors="coerce")
    df = df.dropna(subset=["x_position", "attempt"])
    df["attempt"] = df["attempt"].astype(int)
    df["game_mode"] = df["game_mode"].astype(str)

    return df[["level_id", "timestamp", "x_position", "game_mode", "attempt"]]
