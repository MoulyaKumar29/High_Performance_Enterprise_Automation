import time


class MemoryCache:

    def __init__(self):

        self.cache = {}

        # Cache performance counters
        self.cache_hits = 0
        self.cache_misses = 0
        self.cache_expirations = 0

    def set(self, key, value, ttl=60):

        if ttl <= 0:
            raise ValueError("TTL must be greater than zero")

        expiry_time = time.monotonic() + ttl

        self.cache[key] = (value, expiry_time)

        print(f"Cache stored: {key}")

    def get(self, key, default=None):

        if key not in self.cache:

            self.cache_misses += 1
            print(f"Cache miss: {key}")

            return default

        value, expiry_time = self.cache[key]

        if time.monotonic() >= expiry_time:

            del self.cache[key]

            self.cache_expirations += 1
            self.cache_misses += 1

            print(f"Cache expired: {key}")

            return default

        self.cache_hits += 1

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

    # Cache performance statistics
    def get_stats(self):

        total_requests = self.cache_hits + self.cache_misses

        if total_requests > 0:
            hit_rate = (self.cache_hits / total_requests) * 100
        else:
            hit_rate = 0

        return {
            "cache_hits": self.cache_hits,
            "cache_misses": self.cache_misses,
            "cache_expirations": self.cache_expirations,
            "hit_rate": round(hit_rate, 2)
        }


if __name__ == "__main__":

    cache = MemoryCache()

    # Store data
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

    # Display cache performance statistics
    print("\n===== CACHE PERFORMANCE STATISTICS =====")

    stats = cache.get_stats()

    for key, value in stats.items():
        print(f"{key}: {value}")