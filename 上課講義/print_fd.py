import os
import sys

print("A normal message.")
print("An error message.", file=sys.stderr)

os.write(3, b"A message to file descriptor 3.\n")
