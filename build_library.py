#!/usr/bin/env python3
"""
Build script to compile the C code into a shared library.
Run this once to build the library, then you can import trading_agent.
"""

import subprocess
import sys
import os
from pathlib import Path

def build_library():
    """Compile app.c into a shared library (.dll on Windows)."""
    
    project_dir = Path(__file__).parent
    
    if sys.platform == "win32":
        # Windows: compile to .dll
        output_file = project_dir / "app.dll"
        cmd = [
            "gcc",
            "-shared",
            "-o", str(output_file),
            str(project_dir / "app.c"),
            "-lm"  # Link math library
        ]
        platform_name = "Windows (.dll)"
    elif sys.platform == "darwin":
        # macOS: compile to .dylib
        output_file = project_dir / "libapp.dylib"
        cmd = [
            "gcc",
            "-shared",
            "-fPIC",
            "-o", str(output_file),
            str(project_dir / "app.c"),
            "-lm"
        ]
        platform_name = "macOS (.dylib)"
    else:
        # Linux: compile to .so
        output_file = project_dir / "libapp.so"
        cmd = [
            "gcc",
            "-shared",
            "-fPIC",
            "-o", str(output_file),
            str(project_dir / "app.c"),
            "-lm"
        ]
        platform_name = "Linux (.so)"
    
    print(f"Building for {platform_name}...")
    print(f"Command: {' '.join(cmd)}")
    
    try:
        result = subprocess.run(cmd, check=True, capture_output=True, text=True)
        print(f"✓ Build successful!")
        print(f"✓ Library created at: {output_file}")
        print(f"\nYou can now import the trading agent:")
        print(f"  from trading_agent import TradingAgent")
        print(f"  agent = TradingAgent()")
        print(f"  results = agent.run_simulation()")
        return True
    except subprocess.CalledProcessError as e:
        print(f"✗ Build failed!")
        print(f"Error: {e.stderr}")
        return False
    except FileNotFoundError:
        print("✗ gcc not found. Please install GCC.")
        print("  Windows: Install MinGW (https://www.mingw-w64.org/)")
        print("  macOS: Install Xcode Command Line Tools (xcode-select --install)")
        print("  Linux: apt-get install gcc (or equivalent for your distro)")
        return False

if __name__ == "__main__":
    success = build_library()
    sys.exit(0 if success else 1)
