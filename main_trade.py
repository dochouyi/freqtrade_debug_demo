#!/usr/bin/env python3
"""
Main Freqtrade bot script.
Read the documentation to know what cli arguments you need.
"""

import sys
from freqtrade.main import main

if __name__ == '__main__':
    sys.argv = [
        'freqtrade', 'trade',
        '--config', 'user_data/config.json',
        '--strategy', 'AlphaTrend'
    ]
    main()



