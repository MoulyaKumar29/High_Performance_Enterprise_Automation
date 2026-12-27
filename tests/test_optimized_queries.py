import pytest

from src.database.optimized_queries import get_tasks_page


@pytest.mark.asyncio
async def test_get_tasks_page():

    result = await get_tasks_page(page=1, page_size=5)

    assert result["page"] == 1
    assert result["page_size"] == 5
    assert result["total_tasks"] >= 0
    assert len(result["tasks"]) <= 5


@pytest.mark.asyncio
async def test_pagination_metadata():

    result = await get_tasks_page(page=1, page_size=5)

    expected_pages = (
        result["total_tasks"] + 5 - 1
    ) // 5

    assert result["total_pages"] == expected_pages


@pytest.mark.asyncio
@pytest.mark.parametrize(
    "page, page_size",
    [
        (0, 5),
        (-1, 5),
        (1, 0),
        (1, -5)
    ]
)
async def test_invalid_pagination(page, page_size):

    with pytest.raises(ValueError):

        await get_tasks_page(
            page=page,
            page_size=page_size
        )