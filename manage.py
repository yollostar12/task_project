#!/usr/bin/env python
"""Command-line entry point for Django's management commands."""

import os
import sys


def main():
    """Load project settings and pass command-line arguments to Django."""
    os.environ.setdefault("DJANGO_SETTINGS_MODULE", "todo_project.settings")
    from django.core.management import execute_from_command_line

    execute_from_command_line(sys.argv)


if __name__ == "__main__":
    main()
