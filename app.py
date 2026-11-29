import os
import logging

APP_NAME = "Compliance Demo"

DEBUG = False

USERNAME = os.getenv("APP_USERNAME")
PASSWORD = os.getenv("APP_PASSWORD")

logging.basicConfig(
    level=logging.INFO,
    format="%(levelname)s: %(message)s"
)

def run_app():
    logging.info("Application started successfully")

    if DEBUG:
        logging.warning("Debug mode is enabled")

    print("Application is running")

if __name__ == "__main__":
    run_app()