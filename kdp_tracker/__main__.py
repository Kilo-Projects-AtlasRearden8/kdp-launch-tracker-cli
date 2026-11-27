"""Allow running the tracker as: python -m kdp_tracker"""

import sys

from .cli import main

if __name__ == "__main__":
    sys.exit(main())
