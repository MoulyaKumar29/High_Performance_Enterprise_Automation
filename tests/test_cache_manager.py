from src.cache.cache_manager import CacheManager


def test_singleton_instance():

    manager1 = CacheManager()
    manager2 = CacheManager()

    assert manager1 is manager2


def test_shared_cache():

    manager1 = CacheManager()
    manager2 = CacheManager()

    manager1.get_cache().set("test_user", "Moulya")

    assert manager2.get_cache().get("test_user") == "Moulya"

    manager1.get_cache().delete("test_user")