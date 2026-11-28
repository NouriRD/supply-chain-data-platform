
import logging

from src.utils.logger import get_logger


def test_get_logger_returns_logger(tmp_path):
    log_file = tmp_path / "test.log"

    logger = get_logger(
        "test_pipeline",
        log_file=log_file,
    )

    assert isinstance(logger, logging.Logger)
    assert logger.level == logging.INFO
    assert len(logger.handlers) == 2


def test_logger_does_not_duplicate_handlers(tmp_path):
    log_file = tmp_path / "test_duplicate.log"

    logger = get_logger(
        "test_duplicate",
        log_file=log_file,
    )

    initial_handlers = len(logger.handlers)

    same_logger = get_logger(
        "test_duplicate",
        log_file=log_file,
    )

    assert same_logger is logger
    assert len(logger.handlers) == initial_handlers


def test_logger_writes_to_file(tmp_path):
    log_file = tmp_path / "test_output.log"

    logger = get_logger(
        "test_output",
        log_file=log_file,
    )

    logger.info("Pipeline test completed")

    for handler in logger.handlers:
        handler.flush()

    content = log_file.read_text(encoding="utf-8")

    assert "Pipeline test completed" in content
    assert "INFO" in content
