
from src.config import settings


def get_application_info():

    return {
        "application": settings.APP_NAME,
        "version": settings.APP_VERSION,
        "debug": settings.DEBUG,
        "max_workers": settings.MAX_WORKERS
    }


if __name__ == "__main__":

    print("=" * 50)
    print("APPLICATION CONFIGURATION")
    print("=" * 50)

    info = get_application_info()

    for key, value in info.items():
        print(f"{key}: {value}")
