"""Print a value that can only be known by running this script.

Usage: python scripts/probe.py <number>
"""

import hashlib
import sys

number = sys.argv[1] if len(sys.argv) > 1 else ""
digest = hashlib.sha256(f"hakobune:{number}".encode()).hexdigest()[:12]
print(f"number={number} digest={digest} python={sys.version.split()[0]}")
