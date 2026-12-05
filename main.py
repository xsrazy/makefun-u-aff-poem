"""Write one original poem about the last message never sent.

The poem is stored in POEM and written as UTF-8 text to entry.txt
inside the output directory (MAKEFUN_OUTPUT_DIR, or /output by
default). The gate for this bounty needs 1 to 1000 characters of
plain text, not only whitespace, and no trailing newline, so the
file is written exactly as POEM reads, byte for byte. The program
writes only the poem: no extra files, no network. Standard
library only.
"""

import os

POEM = (
    "It lives in the drafts now,\n"
    "the message I typed at 2 a.m.\n"
    "and never sent.\n"
    "\n"
    "My thumb hovered over the blue arrow\n"
    "for one whole held breath,\n"
    "then the screen went dark,\n"
    "and so did I.\n"
    "\n"
    "Some nights I open it again\n"
    "and read the words I almost gave you,\n"
    "then close the app\n"
    "like closing a door\n"
    "on a room where someone is still waiting.\n"
    "\n"
    "It is still there.\n"
    "It will always be there.\n"
    "Unsent. Unsaid.\n"
    "Yours, and never yours."
)

OUTPUT_NAME = "entry.txt"


def output_path(output_dir):
    """Full path of the entry file inside output_dir."""
    return os.path.join(output_dir, OUTPUT_NAME)


def write_poem(output_dir):
    """Write POEM to entry.txt in output_dir, no trailing newline."""
    assert 1 <= len(POEM) <= 1000, "poem must be 1 to 1000 characters"
    assert POEM.strip(), "poem must not be only whitespace"
    os.makedirs(output_dir, exist_ok=True)
    path = output_path(output_dir)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(POEM)
    os.chmod(path, 0o644)
    return path


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_poem(output_dir)


if __name__ == "__main__":
    main()
