import os
import sys
import logging

LOG_FILE_NAME = "log.txt"
DEFAULT_LOG_LEVEL = logging.DEBUG
DEFAULT_LOG_FORMAT = "%(levelname)s | %(filename)-15s:%(lineno)-4d | %(message)s"

LOG_LEVEL = os.environ.get("LOGLEVEL", DEFAULT_LOG_LEVEL)

# Config default logging
logging.basicConfig(filename=LOG_FILE_NAME, level=LOG_LEVEL,
                    filemode='a', format=DEFAULT_LOG_FORMAT)

logger = logging.getLogger()  # initialize instance of our logger object

console_handler = logging.StreamHandler(sys.stdout)  # Add console output
console_handler.setLevel(LOG_LEVEL)
console_handler.setFormatter(logging.Formatter(DEFAULT_LOG_FORMAT))

logger.addHandler(console_handler)


def logging_example_function() -> None:
    logger.debug("This will be visible only for developers %s %s",
                 DEFAULT_LOG_LEVEL, DEFAULT_LOG_FORMAT)
    logger.info(f"This is production data, also saved to {LOG_FILE_NAME}")
    logger.warning(
        "This is used, when something is missing, but program still can work")
    logger.error(
        "Used inside except blocks together with error objects, contains information about the error")
    logger.critical(
        "Notifies that the program ran into shutdown and couldn't work anymore sys.exit(1) signal. Worst case")


logging_example_function()
