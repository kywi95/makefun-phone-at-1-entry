from pathlib import Path

ENTRY = "I am at 1%, so I saved my last light for this: your charger is still in the taxi."

for folder in (Path("/output"), Path("output")):
    try:
        folder.mkdir(parents=True, exist_ok=True)
        (folder / "entry.txt").write_text(ENTRY, encoding="utf-8")
        break
    except OSError:
        continue
