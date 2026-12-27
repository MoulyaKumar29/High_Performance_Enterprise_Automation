
import asyncio


async def process_task(task_id: int):

    print(f"Worker processing Task {task_id}")

    await asyncio.sleep(2)

    print(f"Task {task_id} completed")


async def worker(worker_id: int, queue: asyncio.Queue):

    while True:

        task_id = await queue.get()

        try:

            if task_id is None:
                break

            print(f"Worker {worker_id} picked Task {task_id}")

            await process_task(task_id)

        finally:

            queue.task_done()


async def main():

    queue = asyncio.Queue()

    # Add 6 tasks to the queue
    for task_id in range(1, 7):
        await queue.put(task_id)

    # Create 3 workers
    workers = [
        asyncio.create_task(worker(worker_id, queue))
        for worker_id in range(1, 4)
    ]

    # Wait until all tasks are completed
    await queue.join()

    # Stop all workers
    for _ in workers:
        await queue.put(None)

    await asyncio.gather(*workers)

    print("\nAll tasks processed successfully!")


if __name__ == "__main__":

    asyncio.run(main())
