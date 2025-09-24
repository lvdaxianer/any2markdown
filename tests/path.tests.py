from pathlib import Path

path = Path("111.md")
## 文件名称 不包括后缀的
print(path.stem)
## 包含 . 的后缀文件
print(path.suffix)
## 从这个语法中 直接删除 .
print(path.suffix[1:])