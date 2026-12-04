
"""
SOFTWARE FJ - Integrated Management System
Universidad Nacional Abierta y a Distancia (UNAD)
Course: Programming - 213023
Group: 28

Main application entry point.
"""

import runpy
from pathlib import Path


def main():
    """Launch the Software FJ graphical interface."""

    print("=" * 60)
    print("SOFTWARE FJ - INTEGRATED MANAGEMENT SYSTEM")
    print("=" * 60)
    print("Starting application...")

    interface_path = Path(__file__).resolve().parent / "interfaz.py"

    runpy.run_path(str(interface_path), run_name="__main__")


if __name__ == "__main__":
    main()
