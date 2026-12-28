import psutil


def get_system_stats():

    # Get CPU usage
    cpu_usage = psutil.cpu_percent(interval=1)

    # Get RAM information
    memory = psutil.virtual_memory()

    total_memory = memory.total / (1024 * 1024)

    used_memory = memory.used / (1024 * 1024)

    return {
        "cpu_usage": cpu_usage,
        "ram_usage": memory.percent,
        "total_memory_mb": round(total_memory, 2),
        "used_memory_mb": round(used_memory, 2)
    }


def main():

    print("\n===== SYSTEM PERFORMANCE MONITOR =====")

    stats = get_system_stats()

    for key, value in stats.items():

        print(f"{key}: {value}")


if __name__ == "__main__":

    main()