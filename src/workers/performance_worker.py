import time
from concurrent.futures import ProcessPoolExecutor


def is_prime(number):

    if number < 2:
        return False

    if number == 2:
        return True

    if number % 2 == 0:
        return False

    for divisor in range(3, int(number ** 0.5) + 1, 2):

        if number % divisor == 0:
            return False

    return True


def count_primes_in_range(bounds):

    start, end = bounds

    count = 0

    for number in range(start, end):

        if is_prime(number):
            count += 1

    return count


def run_sequential():

    start_time = time.perf_counter()

    total = count_primes_in_range((1, 5_000_001))

    end_time = time.perf_counter()

    print("Sequential prime count:", total)

    print(
        f"Sequential time: {end_time - start_time:.2f} seconds"
    )


def run_parallel():

    start_time = time.perf_counter()

    ranges = [
        (1, 1_250_001),
        (1_250_001, 2_500_001),
        (2_500_001, 3_750_001),
        (3_750_001, 5_000_001)
    ]

    with ProcessPoolExecutor(max_workers=4) as executor:

        results = executor.map(count_primes_in_range, ranges)

        total = sum(results)

    end_time = time.perf_counter()

    print("Parallel prime count:", total)

    print(
        f"Parallel time: {end_time - start_time:.2f} seconds"
    )


if __name__ == "__main__":

    print("\n===== SEQUENTIAL PROCESSING =====")

    run_sequential()

    print("\n===== MULTIPROCESSING =====")

    run_parallel()