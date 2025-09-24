"""Define relevant paths to games, logic engine and optimization."""

import os
from pathlib import Path

# Find the project root by looking for math-sdk-2 or similar patterns
def find_project_root():
    current_path = Path(__file__).resolve()

    # Go up until we find the project root (contains games/, src/, etc.)
    for parent in [current_path] + list(current_path.parents):
        if (parent / "games").exists() and (parent / "src").exists():
            return parent

    # Fallback: assume we're in math-sdk-2 or similar
    current_path = Path.cwd()
    for parent in [current_path] + list(current_path.parents):
        if (parent / "games").exists() and (parent / "src").exists():
            return parent

    # Last resort: use current working directory
    return Path.cwd()

PROJECT_PATH = find_project_root()
PATH_TO_ENGINE = PROJECT_PATH
PATH_TO_GAMES = os.path.join(PROJECT_PATH, "games")
OPTIMIZATION_PATH = os.path.join(PROJECT_PATH, "optimization_program")
SETUP_PATH = os.path.join(OPTIMIZATION_PATH, "src", "setup.txt")
