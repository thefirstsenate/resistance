#!/usr/bin/env python3
"""
Runner script that loads environment variables from .env file
using python-dotenv package.

This is optional - you can also set ANTHROPIC_API_KEY directly
in your environment and run resistance.py directly.
"""

import sys
import os

try:
    from dotenv import load_dotenv
except ImportError:
    print("python-dotenv not installed. Installing...")
    import subprocess
    subprocess.check_call([sys.executable, "-m", "pip", "install", "python-dotenv"])
    from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Now import and run the main program
from resistance import main

if __name__ == "__main__":
    print("Loading environment from .env file...")
    if not os.getenv("ANTHROPIC_API_KEY"):
        print("\nERROR: ANTHROPIC_API_KEY not found in .env file.")
        print("Please create a .env file with your API key.")
        print("\nExample .env file:")
        print("ANTHROPIC_API_KEY=your_api_key_here")
        sys.exit(1)

    print("Environment loaded successfully.\n")
    main()
