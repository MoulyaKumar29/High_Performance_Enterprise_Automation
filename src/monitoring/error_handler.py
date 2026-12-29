from src.monitoring.logger import get_logger


# Create application logger
logger = get_logger("error_handler")


def safe_divide(a, b):

    try:

        result = a / b

        logger.info(f"Division successful: {a} / {b}")

        return result

    except ZeroDivisionError:

        logger.exception("Error: Cannot divide by zero")

        return None

    except TypeError:

        logger.exception("Error: Invalid input types")

        return None


def main():

    print("===== APPLICATION ERROR HANDLING =====")

    # Successful operation
    result1 = safe_divide(10, 2)

    print("Result 1:", result1)

    # Division by zero
    result2 = safe_divide(10, 0)

    print("Result 2:", result2)

    # Invalid input
    result3 = safe_divide(10, "hello")

    print("Result 3:", result3)


if __name__ == "__main__":

    main()