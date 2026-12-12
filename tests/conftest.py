"""Shared pytest fixtures."""

from __future__ import annotations

import pytest

# Host-level MemSearch settings that redirect where the code reads and writes.
# A developer machine running the MemSearch plugins exports these globally, which
# would point tests at the real memory directory instead of their tmp_path.
_HOST_MEMSEARCH_ENV = ("MEMSEARCH_DIR", "MEMSEARCH_NO_WATCH")


@pytest.fixture(autouse=True)
def _isolate_from_host_memsearch_env(monkeypatch: pytest.MonkeyPatch) -> None:
    for name in _HOST_MEMSEARCH_ENV:
        monkeypatch.delenv(name, raising=False)
