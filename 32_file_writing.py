text=input("Enter text:")
with open("notes.txt","a",encoding="utf-8") as file:
  file.write(text+"\n")
  print("saved!")
  
