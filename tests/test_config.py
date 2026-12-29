import pytest

from pydantic import ValidationError
from src.config import Settings


def test_development_configuration():

    config = Settings(
        ENVIRONMENT="development",
        DEBUG=True
    )

    assert config.ENVIRONMENT == "development"
    assert config.DEBUG is True


def test_production_configuration():

    config = Settings(
        ENVIRONMENT="production",
        DEBUG=False
    )

    assert config.ENVIRONMENT == "production"
    assert config.DEBUG is False


def test_debug_rejected_in_production():

    with pytest.raises(ValidationError):

        Settings(
            ENVIRONMENT="production",
            DEBUG=True
        )


def test_invalid_worker_count():

    with pytest.raises(ValidationError):

        Settings(MAX_WORKERS=0)


def test_invalid_redis_port():

    with pytest.raises(ValidationError):

        Settings(REDIS_PORT=65536)