
from src.core import get_application_info
from src.config import settings


def test_get_application_info():

    info = get_application_info()

    assert info["application"] == settings.APP_NAME

    assert info["version"] == settings.APP_VERSION

    assert info["debug"] == settings.DEBUG

    assert info["max_workers"] == settings.MAX_WORKERS
