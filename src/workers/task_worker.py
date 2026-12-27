
import asyncio
import time


async def process_task(task_id: int, duration: int):

    print(f"Task {task_id} started")

    await asyncio.sleep(duration)

    print(f"Task {task_id} completed")

    return {
        "task_id": task_id,
        "status": "completed",
        "duration": duration
    }


async def run_concurrent_tasks():

    start_time = time.perf_counter()

    tasks = [
        process_task(1, 3),
        process_task(2, 2),
        process_task(3, 1)
    ]

    results = await asyncio.gather(*tasks)

    end_time = time.perf_counter()

    print("\nTask Results:")

    for result in results:
        print(result)

    print(f"\nTotal execution time: {end_time - start_time:.2f} seconds")

async def run_sequential_tasks():

    start_time = time.perf_counter()

    await process_task(1, 3)
    await process_task(2, 2)
    await process_task(3, 1)

    end_time = time.perf_counter()

    print(
        f"\nSequential execution time: "
        f"{end_time - start_time:.2f} seconds"
    )

if __name__ == "__main__":

    print("\n===== CONCURRENT EXECUTION =====")

    asyncio.run(run_concurrent_tasks())

    print("\n===== SEQUENTIAL EXECUTION =====")

    asyncio.run(run_sequential_tasks())