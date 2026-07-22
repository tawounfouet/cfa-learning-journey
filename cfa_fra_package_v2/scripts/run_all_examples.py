from pathlib import Path
import runpy

root = Path(__file__).resolve().parents[1]
for path in sorted((root / "examples").glob("*.py")):
    print()
    print(f"===== {path.name} =====")
    runpy.run_path(str(path), run_name="__main__")
