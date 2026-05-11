class Logger:
    _instance = None

    # 1. Private-style constructor guard
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._log = []
        return cls._instance

    def log(self, message: str):
        self._log.append(message)
        print(f"[LOG] {message}")

    def get_logs(self) -> list:
        return self._log


if __name__ == "__main__":
    # Get two references to the Logger
    logger1 = Logger()
    logger2 = Logger()

    # Confirm they are the exact same object
    if logger1 is logger2:
        print("Same instance: True")

    # Log through logger1
    logger1.log("Application started.")
    logger1.log("User logged in.")
    logger1.log("Data fetched successfully.")

    # Read logs through logger2
    print(f"\nTotal logs recorded: {len(logger2.get_logs())}")
    print("Logs via logger2:", logger2.get_logs())
