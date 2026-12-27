"""Santa's backup reindeer, ninth in the tryouts and still bitter."""
from pathlib import Path

line = 'Sir Prance-a-Lot: fully trained, deeply available, and still not over finishing ninth in the tryouts.'
out = Path("/output/entry.txt")
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(line + "\n", encoding="utf-8")
