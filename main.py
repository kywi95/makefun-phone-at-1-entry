from pathlib import Path

ENTRY = "I'm at 1% and chose this over the map: your charger is in my coat, my coat is in the taxi."

for folder in (Path("/output"), Path("output")):
    try:
        folder.mkdir(parents=True, exist_ok=True)
        (folder / "entry.txt").write_text(ENTRY, encoding="utf-8")
        break
    except OSError:
        continue
