"""Trivial Snowpark stored-procedure handler — demo for pinky-provider git artifact_source."""

from __future__ import annotations


def main(session, args=None):
    """Return a hello payload (no external deps beyond snowflake-snowpark-python)."""
    return {"hello": "pinky", "args": args or {}}
