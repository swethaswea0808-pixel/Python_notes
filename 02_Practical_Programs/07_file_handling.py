from pathlib import Path

path = Path("my_notes.txt")
note = input("Write a note: ")
with path.open("a", encoding="utf-8") as file:
    file.write(note + "\\n")

print("Saved notes:")
print(path.read_text(encoding="utf-8"))
