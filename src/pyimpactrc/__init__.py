from importlib.metadata import PackageNotFoundError, version

try:
    __version__ = version("pyimpactrc")
except PackageNotFoundError:  # running from a source tree that isn't installed
    __version__ = "0.0.0+unknown"


def main() -> None:
    print("Hello from pyimpactrc!")
