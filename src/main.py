"""Application entry point."""

import os

from loguru import logger

from app.greeter import greet


def main() -> None:
    """Log a greeting for the name in the NAME environment variable."""
    logger.info(greet(os.environ.get("NAME", "world")))


if __name__ == "__main__":
    main()
