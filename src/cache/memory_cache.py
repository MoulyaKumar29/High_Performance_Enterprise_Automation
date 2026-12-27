import time


class MemoryCache:

    def __init__(self):

        self.cache = {}

    def set(self, key, value, ttl=60):

        if ttl <= 0:
            raise ValueError("TTL must be greater than zero")

        expiry_time = time.monotonic() + ttl

        self.cache[key] = (value, expiry_time)

        print(f"Cache stored: {key}")

    def get(self, key, default=None):

        if key not in self.cache:
            print(f"Cache miss: {key}")
            return default

        value, expiry_time = self.cache[key]

        if time.monotonic() >= expiry_time:

            del self.cache[key]

            print(f"Cache expired: {key}")

            return default

        print(f"Cache hit: {key}")

        return value

    def delete(self, key):

        if key in self.cache:

            del self.cache[key]

            print(f"Cache deleted: {key}")

            return True

        return False

    def clear(self):

        self.cache.clear()

        print("Cache cleared")


if __name__ == "__main__":

    cache = MemoryCache()

    # Store data for 10 seconds
    cache.set("username", "Moulya", ttl=10)

    # Retrieve cached data
    result = cache.get("username")

    print("Retrieved value:", result)

        # Test cache expiration
    cache.set("temporary", "Temporary Data", ttl=2)

    print("Before expiration:", cache.get("temporary"))

    print("\nWaiting for cache to expire...")

    time.sleep(3)

    print("After expiration:", cache.get("temporary"))

    # Try retrieving a missing key
    cache.get("email")

    # Delete cached data
    cache.delete("username")