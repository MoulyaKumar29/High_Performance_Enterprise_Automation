from src.monitoring.system_monitor import get_system_stats


def test_system_stats():

    stats = get_system_stats()

    # Check required fields
    assert "cpu_usage" in stats
    assert "ram_usage" in stats
    assert "total_memory_mb" in stats
    assert "used_memory_mb" in stats

    # Check CPU and RAM percentages
    assert 0 <= stats["cpu_usage"] <= 100
    assert 0 <= stats["ram_usage"] <= 100

    # Check memory values
    assert stats["total_memory_mb"] > 0
    assert stats["used_memory_mb"] > 0