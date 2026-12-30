import logging
# logging.basicConfig(level=logging.DEBUG, format='%(asctime)s -v%(name)s - %(levelname)s - %(message)s'),

'''
logging.basicConfig(level=logging.DEBUG)

logging.debug("This is debug message")   # Detailed information useful for debugging.
logging.info("This is info message")   # General information about program execution.
logging.warning("This is warning message") # Something unexpected happened, but the program can continue.
logging.error("This is error message")  # A serious problem occurred in an operation.
logging.critical("This is critical message")   # A very serious error that may prevent the application from continuing.

'''
logging.basicConfig(
    level=logging.DEBUG,
    format="%(asctime)s - %(levelname)s - %(message)s"
)
logging.info("Applicatio has started")
logging.warning("Low memeory place available")
logging.error("Something went wrong")