import time
import pytest

from src.cache.memory_cache import MemoryCache


def test_store_and_retrieve():

    cache = MemoryCache()

    cache.set("name", "Moulya")

    assert cache.get("name") == "Moulya"


def test_missing_key():

    cache = MemoryCache()

    assert cache.get("unknown") is None


def test_missing_key_with_default():

    cache = MemoryCache()

    assert cache.get("unknown", "Default") == "Default"


def test_delete_cache():

    cache = MemoryCache()

    cache.set("name", "Moulya")

    assert cache.delete("name") is True
    assert cache.get("name") is None


def test_clear_cache():

    cache = MemoryCache()

    cache.set("name", "Moulya")
    cache.set("city", "Mysore")

    cache.clear()

    assert cache.get("name") is None
    assert cache.get("city") is None


def test_cache_expiration():

    cache = MemoryCache()

    cache.set("temporary", "Data", ttl=0.05)

    assert cache.get("temporary") == "Data"

    time.sleep(0.1)

    assert cache.get("temporary") is None


def test_invalid_ttl():

    cache = MemoryCache()

    with pytest.raises(ValueError):
        cache.set("name", "Moulya", ttl=0)

def test_cache_statistics():

    cache = MemoryCache()

    cache.set("name", "Moulya")

    cache.get("name")
    cache.get("unknown")

    stats = cache.get_stats()

    assert stats["cache_hits"] == 1
    assert stats["cache_misses"] == 1
    assert stats["cache_expirations"] == 0
    assert stats["hit_rate"] == 50.0