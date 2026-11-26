"""Tell a Whole Story in 32 Characters.

A Wi-Fi network name is the shortest story a stranger ever reads: thirty
characters glimpsed in a phone's network list. This one implies a whole
breakup -- a password chosen in happier times, still guarding the router
long after the relationship ended.

Running this file writes the network name to
``$MAKEFUN_OUTPUT_DIR/entry.txt`` (default ``/output``), no trailing newline.
"""

import os

ENTRY = "MyExMovedOut_ButKeptTheWiFi"


def get_entry() -> str:
    """Return the Wi-Fi network name."""
    return ENTRY


def write_entry(output_dir: str | None = None) -> str:
    """Write the entry to entry.txt inside output_dir and return its path."""
    directory = output_dir or os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(get_entry())
    return path


def main() -> None:
    """Write the entry and print where it went."""
    print(write_entry())


if __name__ == "__main__":
    main()
