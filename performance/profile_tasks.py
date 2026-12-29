import cProfile
import pstats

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


def count_primes(limit):

    count = 0

    for number in range(2, limit):

        if is_prime(number):
            count += 1

    return count


def main():

    print("===== PYTHON PERFORMANCE PROFILING =====")

    profiler = cProfile.Profile()

    # Start profiling
    profiler.enable()

    result = count_primes(100_000)

    # Stop profiling
    profiler.disable()

    print("\nTotal prime numbers:", result)

    print("\n===== PERFORMANCE REPORT =====")

    stats = pstats.Stats(profiler)

    stats.sort_stats("cumulative")

    stats.print_stats(10)


if __name__ == "__main__":

    main()