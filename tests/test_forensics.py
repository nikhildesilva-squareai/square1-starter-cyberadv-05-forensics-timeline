"""Tests for the forensics pipeline — all three should FAIL against stubs."""

import os
import pandas as pd
import pytest

from forensics.loader import load_artifacts
from forensics.normalizer import normalize_timestamps
from forensics.correlator import build_timeline


# ------------------------------------------------------------------ #
# Helpers
# ------------------------------------------------------------------ #

def _write_mini_csv(path, filename, content):
    """Write a tiny CSV file for testing."""
    filepath = os.path.join(path, filename)
    with open(filepath, "w", encoding="utf-8") as f:
        f.write(content)


def _create_evidence_dir(tmp_path):
    """Create a minimal evidence directory with four tiny CSVs."""
    _write_mini_csv(tmp_path, "filesystem_events.csv",
        "event_id,timestamp,hostname,file_path,action,user,process_name,file_hash_sha256,file_size_bytes\n"
        "FS-000001,2026-06-18T10:00:00+00:00,HOST-WS042,/tmp/test.txt,create,j.smith,explorer.exe,abc123,1024\n"
        "FS-000002,2026-06-18T10:05:00+00:00,HOST-WS017,/tmp/doc.pdf,modify,a.martinez,acrobat.exe,def456,2048\n"
    )
    _write_mini_csv(tmp_path, "network_connections.csv",
        "conn_id,timestamp,src_ip,src_port,dest_ip,dest_port,protocol,bytes_sent,bytes_received,hostname,process_name\n"
        "NET-000001,2026-06-18T10:01:00+00:00,10.1.1.10,54321,198.51.100.5,443,TCP,512,1024,HOST-WS042,chrome.exe\n"
    )
    _write_mini_csv(tmp_path, "process_events.csv",
        "event_id,timestamp,hostname,pid,parent_pid,process_name,command_line,user,action\n"
        "PROC-000001,2026-06-18T10:00:30+00:00,HOST-WS042,1234,800,chrome.exe,chrome.exe,j.smith,start\n"
    )
    _write_mini_csv(tmp_path, "auth_events.csv",
        "event_id,timestamp,hostname,username,auth_type,source_ip,success,failure_reason\n"
        "AUTH-000001,2026-06-18T09:55:00+00:00,HOST-WS042,j.smith,interactive,10.1.1.10,true,\n"
    )
    return str(tmp_path)


# ------------------------------------------------------------------ #
# Tests
# ------------------------------------------------------------------ #

def test_load_artifacts_returns_dict(tmp_path):
    """load_artifacts should return a dict with exactly four source keys."""
    evidence_dir = _create_evidence_dir(tmp_path)
    result = load_artifacts(evidence_dir)

    assert isinstance(result, dict), "Expected a dict"
    expected_keys = {
        "filesystem_events",
        "network_connections",
        "process_events",
        "auth_events",
    }
    assert set(result.keys()) == expected_keys, (
        f"Expected keys {expected_keys}, got {set(result.keys())}"
    )
    for key, df in result.items():
        assert isinstance(df, pd.DataFrame), f"{key} should be a DataFrame"
        assert len(df) > 0, f"{key} should not be empty"


def test_normalize_timestamps_parses(tmp_path):
    """normalize_timestamps should parse mixed date strings into datetimes."""
    evidence_dir = _create_evidence_dir(tmp_path)
    artifacts = {
        "test_source": pd.DataFrame({
            "timestamp": [
                "2026-06-18T10:00:00+00:00",
                "2026-06-18 14:30:00",
                "2026-06-19T08:15:00Z",
            ],
            "value": [1, 2, 3],
        })
    }

    result = normalize_timestamps(artifacts)

    assert "test_source" in result
    df = result["test_source"]
    assert pd.api.types.is_datetime64_any_dtype(df["timestamp"]), (
        "timestamp column should be datetime dtype after normalisation"
    )


def test_timeline_ordered(tmp_path):
    """build_timeline should return a single DataFrame sorted by timestamp."""
    ts = pd.to_datetime([
        "2026-06-18T12:00:00+00:00",
        "2026-06-18T10:00:00+00:00",
        "2026-06-18T11:00:00+00:00",
    ])

    normalized = {
        "source_a": pd.DataFrame({
            "timestamp": [ts[0], ts[1]],
            "hostname": ["HOST-A", "HOST-B"],
        }),
        "source_b": pd.DataFrame({
            "timestamp": [ts[2]],
            "hostname": ["HOST-C"],
        }),
    }

    result = build_timeline(normalized)

    assert isinstance(result, pd.DataFrame), "Expected a DataFrame"
    assert len(result) == 3, "Should contain all events from both sources"
    timestamps = result["timestamp"].tolist()
    assert timestamps == sorted(timestamps), "Timeline must be sorted by timestamp"
    assert "source" in result.columns, "Timeline must have a 'source' column"
