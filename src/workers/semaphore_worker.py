
import asyncio
import time


# Maximum number of tasks running simultaneously
MAX_CONCURRENT_TASKS = 3

semaphore = asyncio.Semaphore(MAX_CONCURRENT_TASKS)


async def process_task(task_id: int):

    async with semaphore:

        print(f"Task {task_id} started")

        await asyncio.sleep(2)

        print(f"Task {task_id} completed")


async def main():

    start_time = time.perf_counter()

    tasks = [
        process_task(task_id)
        for task_id in range(1, 11)
    ]

    await asyncio.gather(*tasks)

    end_time = time.perf_counter()

    print("\nAll tasks completed!")

    print(
        f"Maximum concurrent tasks: {MAX_CONCURRENT_TASKS}"
    )

    print(
        f"Total execution time: {end_time - start_time:.2f} seconds"
    )


if __name__ == "__main__":

    asyncio.run(main())
