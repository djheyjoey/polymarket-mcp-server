"""Redaction helpers for error messages."""
import re

_HEX_RUN_RE = re.compile(r"[0-9a-fA-F]{16,}")


def safe_error_message(exc: BaseException) -> str:
    """Redact hex runs of 16+ chars from an exception message before logging.

    str(pydantic.ValidationError) echoes a truncated copy of the invalid
    input_value (pydantic 2.13.5: two ~23-hex-char runs around '...' for a
    64-char key), so a malformed POLYGON_PRIVATE_KEY would otherwise put
    184 bits of key material into the log.
    """
    return _HEX_RUN_RE.sub(
        lambda match: f"[REDACTED:{len(match.group(0))} hex chars]", str(exc)
    )
