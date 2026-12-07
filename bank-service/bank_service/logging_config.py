import logging
import os


# One log format for the whole app; level comes from LOG_LEVEL (default INFO)
def configure_logging() -> None:
    logging.basicConfig(
        level=os.environ.get("LOG_LEVEL", "INFO"),
        format="%(asctime)s %(levelname)s [%(name)s] %(message)s",
    )
