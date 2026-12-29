import logging

from logging.handlers import RotatingFileHandler

from src.monitoring.logger import get_logger, LOG_FILE


def test_logger_configuration():

    logger = get_logger("test_configuration")

    assert logger.level == logging.INFO
    assert logger.propagate is False


def test_logger_handlers():

    logger = get_logger("test_handlers")

    assert any(
        isinstance(handler, RotatingFileHandler)
        for handler in logger.handlers
    )

    assert any(
        type(handler) is logging.StreamHandler
        for handler in logger.handlers
    )


def test_logger_no_duplicate_handlers():

    logger1 = get_logger("test_duplicate")

    handler_count = len(logger1.handlers)

    logger2 = get_logger("test_duplicate")

    assert logger1 is logger2
    assert len(logger2.handlers) == handler_count


def test_logger_writes_to_file():

    logger = get_logger("test_file_output")

    message = "Automated logging test successful"

    logger.info(message)

    for handler in logger.handlers:
        handler.flush()

    assert LOG_FILE.exists()

    content = LOG_FILE.read_text(encoding="utf-8")

    assert message in content