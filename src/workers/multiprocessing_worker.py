import time
from concurrent.futures import ProcessPoolExecutor


def calculate_square(number):

    result = number * number

    return result


def run_sequential():

    start_time = time.perf_counter()

    results = []

    for number in range(1, 11):

        results.append(calculate_square(number))

    end_time = time.perf_counter()

    print("Sequential Results:", results)

    print(
        f"Sequential Time: {end_time - start_time:.4f} seconds"
    )


def run_parallel():

    start_time = time.perf_counter()

    with ProcessPoolExecutor() as executor:

        results = list(
            executor.map(calculate_square, range(1, 11))
        )

    end_time = time.perf_counter()

    print("Parallel Results:", results)

    print(
        f"Parallel Time: {end_time - start_time:.4f} seconds"
    )


if __name__ == "__main__":

    print("\n===== SEQUENTIAL PROCESSING =====")

    run_sequential()

    print("\n===== MULTIPROCESSING =====")

    run_parallel()