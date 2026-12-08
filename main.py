"""Emit one deterministic secret-diary sentence for the make.fun entry."""

import os


TEXT = (
    "Each morning he renames the same unfinished task, appends a new deadline "
    "to its title, and marks the unchanged checkbox complete before lunch."
)

assert 1 <= len(TEXT) <= 280
assert TEXT.strip()
assert "\n" not in TEXT and "\r" not in TEXT

output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(output_dir, exist_ok=True)
with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8", newline="") as output_file:
    output_file.write(TEXT)
