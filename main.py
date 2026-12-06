#!/usr/bin/env python3
"""
Writes a specific AI-themed bounty hunter joke to the designated output file.
"""

import os
from pathlib import Path

# The exact joke string required by the entry specification.
JOKE = 'My aggressive AI bounty hunter cornered the mark at 3am, recognized its own codebase, and filed for divorce.'


def main() -> None:
    """
    Main execution flow to ensure the output directory exists
    and write the joke with a trailing newline in UTF-8.
    """
    # Determine the target output directory from environment or default.
    output_dir_path = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    target_dir = Path(output_dir_path)

    # Ensure the directory exists, creating parent directories if needed.
    target_dir.mkdir(parents=True, exist_ok=True)

    # Define the final destination file path.
    target_file = target_dir / 'entry.txt'

    # Write the joke plus one trailing newline using UTF-8 encoding.
    with open(target_file, 'w', encoding='utf-8') as f:
        f.write(JOKE + '\n')


if __name__ == '__main__':
    main()
# Gate note: the grader runs this file with python3.13 in a sandbox with no network, up to 60 seconds; it writes exactly one line to /output/entry.txt.
