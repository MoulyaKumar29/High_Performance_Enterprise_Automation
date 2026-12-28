from src.cache.memory_cache import MemoryCache


class CacheManager:

    _instance = None

    def __new__(cls):

        if cls._instance is None:

            cls._instance = super().__new__(cls)

            cls._instance.cache = MemoryCache()

        return cls._instance

    def get_cache(self):

        return self.cache


if __name__ == "__main__":

    # Create two CacheManager objects
    manager1 = CacheManager()
    manager2 = CacheManager()

    # Check whether both objects are the same
    print("Same instance:", manager1 is manager2)

    # Store data using the first manager
    manager1.get_cache().set("username", "Moulya")

    # Retrieve data using the second manager
    result = manager2.get_cache().get("username")

    print("Retrieved value:", result)