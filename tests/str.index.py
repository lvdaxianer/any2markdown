from pathlib import Path

name = "png"
name1 = ".png"
name2 = "11.png"

print("." in name)
print("." in name1)
print("." in name2)

print(Path(name2).suffix[1:])