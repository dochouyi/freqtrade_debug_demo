#!/usr/bin/env python3
"""
Main Freqtrade bot script.
Read the documentation to know what cli arguments you need.
"""

import sys

if sys.version_info < (3, 10):  # pragma: no cover
    sys.exit("Freqtrade requires Python version >= 3.10")
from freqtrade.main import main



if __name__ == '__main__':
    main()



