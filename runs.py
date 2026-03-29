from flask import Blueprint, request
from sqlalchemy import and_

from app.database import db
from app.models.run import RunEvent
from app.services.parser import parse_run_payload

runs_bp = Blueprint("runs", __name__)


@runs_bp.post("/ingest")
def ingest_runs():
    payload = request.get_json(silent=True) or {}
    try:
        df = parse_run_payload(payload)
    except ValueError as exc:
        return {"error": str(exc)}, 400

    events = [
        RunEvent(
            level_id=int(row.level_id),
            timestamp=str(row.timestamp),
            x_position=float(row.x_position),
            game_mode=str(row.game_mode),
            attempt=int(row.attempt),
        )
        for row in df.itertuples(index=False)
    ]

    db.session.add_all(events)
    db.session.commit()

    return {"inserted": len(events)}, 201


@runs_bp.get("")
def list_runs():
    mode = request.args.get("mode")
    min_attempt = request.args.get("min_attempt", type=int)
    max_attempt = request.args.get("max_attempt", type=int)

    filters = []
    if mode:
        filters.append(RunEvent.game_mode == mode)
    if min_attempt is not None:
        filters.append(RunEvent.attempt >= min_attempt)
    if max_attempt is not None:
        filters.append(RunEvent.attempt <= max_attempt)

    query = RunEvent.query
    if filters:
        query = query.filter(and_(*filters))

    rows = query.order_by(RunEvent.id.desc()).limit(1000).all()
    return {"items": [row.to_dict() for row in rows]}


@runs_bp.get("/heatmap")
def heatmap_data():
    mode = request.args.get("mode")
    min_attempt = request.args.get("min_attempt", type=int)
    max_attempt = request.args.get("max_attempt", type=int)
    level_id = request.args.get("level_id", type=int)
    bin_size = request.args.get("bin_size", default=100.0, type=float)

    query = RunEvent.query
    if mode:
        query = query.filter(RunEvent.game_mode == mode)
    if min_attempt is not None:
        query = query.filter(RunEvent.attempt >= min_attempt)
    if max_attempt is not None:
        query = query.filter(RunEvent.attempt <= max_attempt)
    if level_id is not None:
        query = query.filter(RunEvent.level_id == level_id)

    rows = query.all()
    bins = {}
    for row in rows:
        bucket_start = int(row.x_position // bin_size) * int(bin_size)
        key = f"{bucket_start}-{bucket_start + int(bin_size)}"
        bins[key] = bins.get(key, 0) + 1

    items = []
    for key, count in sorted(bins.items()):
        start, end = key.split("-")
        items.append(
            {
                "bin": key,
                "start_x": int(start),
                "end_x": int(end),
                "count": count,
            }
        )
    return {"items": items, "bin_size": bin_size}
