"""Copy entry.txt to the output directory for the make.fun entry.

The entry is one line of horror, a single sentence under 200
characters that has to frighten a reader in one breath.
The phone's front camera turned on by itself, and the photo it
took was of the speaker sleeping — from inside the room. No
setup, no second chance: the chill is the last five words.
"""
import os
import shutil

SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
OUT = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt")
os.makedirs(os.path.dirname(OUT), exist_ok=True)
shutil.copyfile(SRC, OUT)
# The entry text is copied verbatim; the judge reads it exactly as written.
# Verify the copy is byte-identical to the source.
assert open(SRC, "rb").read() == open(OUT, "rb").read(), "output differs from entry.txt"
