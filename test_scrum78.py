"""
Tests for SCRUM-78:
  - Handshake preset added to DEFAULT_COMMANDS with a valid JSON-serializable payload.
  - Default-commands UI column layout now scales with DEFAULT_COMMANDS instead of
    hardcoding exactly five columns.
"""

import json
import pytest
from utilities import DEFAULT_COMMANDS, default_command_column_indices


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def _find_command(name: str):
    """Return the DEFAULT_COMMANDS entry with the given name, or None."""
    return next((c for c in DEFAULT_COMMANDS if c["name"] == name), None)


# ---------------------------------------------------------------------------
# Handshake preset – utilities.py
# ---------------------------------------------------------------------------

def test_handshake_preset_exists():
    """Handshake must be present in DEFAULT_COMMANDS."""
    assert _find_command("Handshake") is not None


def test_handshake_payload_is_json_serializable():
    """Handshake payload must round-trip through json.dumps without raising."""
    cmd = _find_command("Handshake")
    assert cmd is not None, "Handshake command missing"
    serialised = json.dumps(cmd["payload"])
    assert json.loads(serialised) == cmd["payload"]


def test_handshake_payload_has_required_fields():
    """Handshake payload must carry the three fields added in SCRUM-78."""
    cmd = _find_command("Handshake")
    assert cmd is not None, "Handshake command missing"
    payload = cmd["payload"]
    assert payload.get("action") == "handshake"
    assert "client" in payload
    assert "version" in payload


# ---------------------------------------------------------------------------
# Dynamic column layout – utilities.default_command_column_indices
# ---------------------------------------------------------------------------

def test_column_indices_length_matches_default_commands():
    """Column count must equal the number of DEFAULT_COMMANDS, not a hardcoded value."""
    indices = default_command_column_indices()
    assert len(indices) == len(DEFAULT_COMMANDS)


def test_column_indices_are_zero_based_consecutive():
    """Column indices must be 0 … N-1 so every command gets exactly one column."""
    indices = default_command_column_indices()
    assert indices == tuple(range(len(DEFAULT_COMMANDS)))


def test_column_indices_no_longer_hardcode_five():
    """
    Before SCRUM-78 the frame used (0, 1, 2, 3, 4) – five columns.
    Now that Handshake was added there are more than five commands,
    so the returned tuple must differ from the old hardcoded value.
    """
    assert default_command_column_indices() != (0, 1, 2, 3, 4)


def test_handshake_column_is_covered():
    """The Handshake command's column index must be included in the configured range."""
    handshake_index = next(
        i for i, c in enumerate(DEFAULT_COMMANDS) if c["name"] == "Handshake"
    )
    assert handshake_index in default_command_column_indices()
