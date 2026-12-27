import asyncio

from sqlalchemy import select, func

from src.database.db import AsyncSessionLocal
from src.models.task import Task


async def get_tasks_page(page=1, page_size=5):

    if page < 1 or page_size < 1:
        raise ValueError("Page and page size must be positive")

    offset = (page - 1) * page_size

    async with AsyncSessionLocal() as session:

        # Count total tasks
        count_query = select(func.count()).select_from(Task)

        total_result = await session.execute(count_query)

        total_tasks = total_result.scalar_one()

        # Fetch tasks using pagination
        query = (
            select(Task)
            .order_by(Task.created_at.desc(), Task.id.desc())
            .limit(page_size)
            .offset(offset)
        )

        result = await session.execute(query)

        tasks = result.scalars().all()

        return {
            "page": page,
            "page_size": page_size,
            "total_tasks": total_tasks,
            "total_pages": (total_tasks + page_size - 1) // page_size,
            "tasks": [
                {
                    "id": task.id,
                    "name": task.name,
                    "status": task.status
                }
                for task in tasks
            ]
        }


async def main():

    print("===== DATABASE PAGINATION =====")

    result = await get_tasks_page(page=3, page_size=5)

    for key, value in result.items():
        print(f"{key}: {value}")


if __name__ == "__main__":

    asyncio.run(main())