from pathlib import Path

dir_path = r"E:\my-project\any2markdown\tests"
path = Path(dir_path)
lists = [str(item) for item in list(path.iterdir()) if item.is_file()]

print(lists)
print(type(lists[0]))