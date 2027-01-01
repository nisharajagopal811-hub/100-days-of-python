try:
  with open("notes.txt",encoding="utf-8") as file:
    print(file.read())
except FileNotFoundError:
  print(File not found.")
