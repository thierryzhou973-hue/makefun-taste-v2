"""Taste of home one-liner entry.

One named dish and one doable trick: noodles toasted
in schmaltz until amber, dropped into the soup at the
last minute so they stay silky instead of swelling.
The closing image keeps it warm and specific.
"""
import os

DISH = "Mom's chicken soup tastes like home"
TRICK = "she toasts the noodles in schmaltz until amber"
FINISH = "drops them in at the last minute — nutty, silky, Sunday in a spoon."
ENTRY = DISH + " because " + TRICK + " and " + FINISH


def write_entry():
    """Write the recipe line to entry.txt in the output folder."""
    assert "schmaltz" in ENTRY, "the trick must stay specific"
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    return path


if __name__ == "__main__":
    print(write_entry())
    print(ENTRY)
