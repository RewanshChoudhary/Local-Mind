"""LocalMind engine entry point."""


import logging


logging.basicConfig(level=logging.INFO,format="%(asctime)s - %(name)s - %(levelname)s - %(message)s")

def main() -> None:
    """Run the LocalMind engine application."""
    print("LocalMind engine starting...")


if __name__ == "__main__":
    main()