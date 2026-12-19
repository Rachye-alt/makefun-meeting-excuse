#!/usr/bin/env python3
"""Write one boss-ready excuse for a forgotten meeting to the entry file.

The joke: preparation so complete it felt like attendance.
"""

from pathlib import Path

line = "I prepared so thoroughly that I accidentally attended the meeting in my head and marked it done."
output = Path("/output/entry.txt")
output.parent.mkdir(parents=True, exist_ok=True)
output.write_text(line + "\n", encoding="utf-8")
print(line)
