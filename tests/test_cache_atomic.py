"""Cache writes must be atomic: no torn file, no leftover .tmp."""
from __future__ import annotations

import os

import pytest

from localforge import cache


@pytest.fixture
def cache_dir(tmp_path, monkeypatch):
    d = str(tmp_path / "lfcache")
    monkeypatch.setenv("LOCALFORGE_CACHE_DIR", d)
    return d


def test_save_leaves_no_tmp_file(cache_dir):
    cache.save_recommendations({"budget_mb": 1})
    assert os.listdir(cache_dir) == ["recommendations.json"]


def test_second_save_replaces_first(cache_dir):
    cache.save_recommendations({"budget_mb": 1})
    cache.save_recommendations({"budget_mb": 2})
    assert cache.load_cached_recommendations()["budget_mb"] == 2
    assert os.listdir(cache_dir) == ["recommendations.json"]
