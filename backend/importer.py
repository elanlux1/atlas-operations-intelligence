"""Transactional, offline TD-002 admission. No CLI path or tenant overrides."""
import csv
import hashlib
import io
import json
from pathlib import Path
from typing import Any, TypedDict

import psycopg
from psycopg.types.json import Jsonb

HERE = Path(__file__).parent
ROOT = Path("/sources")


class Source(TypedDict):
    tenant: str
    path: str
    fields: int
    rows: int
    git_blob: str
    sha256: str


SOURCES: dict[str, Source] = json.loads((HERE / "sources.json").read_text())


def verified_bytes(source: Source) -> bytes:
    path = ROOT / source["path"]
    if path.resolve(strict=True) != path:
        raise ValueError("Unexpected source path")
    data = path.read_bytes()
    blob = hashlib.sha1(f"blob {len(data)}\0".encode() + data).hexdigest()
    if blob != source["git_blob"] or hashlib.sha256(data).hexdigest() != source["sha256"]:
        raise ValueError("Unrecognised source version")
    return data


def admit(db: psycopg.Connection[tuple[Any, ...]], kind: str) -> None:
    source = SOURCES[kind]
    data = verified_bytes(source)
    key = (source["tenant"], kind)
    metadata = (source["path"], source["sha256"], source["git_blob"], source["rows"])
    saved = db.execute(
        """SELECT path, sha256, git_blob, row_count, original,
                  (SELECT count(*) FROM evidence.record WHERE tenant=%s AND kind=%s)
           FROM evidence.source WHERE tenant=%s AND kind=%s""",
        key + key,
    ).fetchone()
    if saved is not None:
        if saved != (*metadata, data, source["rows"]):
            raise ValueError("Archived version mismatch")
        return

    db.execute(
        """INSERT INTO evidence.source
           (tenant, kind, path, sha256, git_blob, row_count, original)
           VALUES (%s,%s,%s,%s,%s,%s,%s)""",
        (*key, *metadata, data),
    )
    reader = csv.reader(io.StringIO(data.decode("utf-8-sig"), newline=""), strict=True)
    header = next(reader)
    if len(set(header)) != source["fields"] or len(header) != source["fields"]:
        raise ValueError("Unexpected schema")
    seen: set[str] = set()
    with db.cursor().copy(
        "COPY evidence.record (tenant,kind,source_id,ordinal,fields) FROM STDIN"
    ) as stream:
        for ordinal, values in enumerate(reader, 1):
            fields = dict(zip(header, values, strict=True))
            # The first column is the audited primary key for every TD-002 file.
            if not values[0].strip() or values[0] in seen:
                raise ValueError("Invalid primary key")
            seen.add(values[0])
            stream.write_row((*key, values[0], ordinal, Jsonb(fields)))
    if len(seen) != source["rows"]:
        raise ValueError("Unexpected record count")


def load(db: psycopg.Connection[tuple[Any, ...]]) -> None:
    with db.transaction():
        db.execute("SELECT pg_advisory_xact_lock(27001)")
        db.execute((HERE / "001_history.sql").read_text())
        for kind in SOURCES:
            admit(db, kind)


if __name__ == "__main__":
    try:
        with psycopg.connect() as conn:
            load(conn)
    except Exception as error:
        raise SystemExit(f"Historical import failed ({type(error).__name__})") from None
    print("Historical import verified", sum(s["rows"] for s in SOURCES.values()), "records")
