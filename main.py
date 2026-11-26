"""Write one exhausted AI agent's commit message to the entry directory.
The line turns an imagined function into the agent's late-night repair job.
The program honors MAKEFUN_OUTPUT_DIR and defaults to /output.
"""

import os
from pathlib import Path


LINE = "fix: hallucinated the function, now wrote it"

if not LINE.strip():
    raise ValueError("The entry line must not be empty or whitespace-only.")
if len(LINE) > 139:
    raise ValueError("The entry line must be at most 139 characters.")

output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
output_dir.mkdir(parents=True, exist_ok=True)
(output_dir / "entry.txt").write_bytes(LINE.encode("utf-8"))
