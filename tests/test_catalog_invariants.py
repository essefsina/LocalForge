"""Catalog invariants not covered by test_catalog.py."""
from localforge.models import CATALOG, HEADROOM_FACTOR, recommend


def test_catalog_ids_unique():
    ids = [m["id"] for m in CATALOG]
    assert len(ids) == len(set(ids))


def test_catalog_vram_positive():
    assert all(m["vram_mb"] > 0 for m in CATALOG)


def test_recommend_without_gpu_fits_nothing():
    rec = recommend(None)
    assert rec["gpu"] is None
    assert rec["budget_mb"] == 0
    assert rec["fits"] == []
    assert rec["top_pick"] is None
    assert rec["fastest"] is None
    assert len(rec["too_big"]) == len(CATALOG)


def test_headroom_factor_leaves_margin():
    assert 0 < HEADROOM_FACTOR < 1
