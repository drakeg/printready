"""Runtime settings with safe, reproducible defaults."""
import os

def _positive_int(name, default):
    raw = os.getenv(name)
    if raw is None:
        return default
    try:
        value = int(raw)
    except ValueError as exc:
        raise ValueError(f"{name} must be a positive integer") from exc
    if value <= 0:
        raise ValueError(f"{name} must be a positive integer")
    return value

def inspection_limits():
    return {"max_bytes": _positive_int("PRINTREADY_MAX_BYTES", 50_000_000),
            "max_faces": _positive_int("PRINTREADY_MAX_FACES", 500_000)}
