from pathlib import Path

current_dir = Path.cwd()
current_file = Path(__file__).name

print(f"Files in {current_dir}:")
for x in current_dir.iterdir():
    if x.name == current_file:
        continue
    print(f" - {x.name}")
    if x.is_file():
        content = x.read_text(encoding='utf-8')
        print(f"  content: {content}")