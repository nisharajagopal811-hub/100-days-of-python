text=input("Enter a sentence;").lower()
count={}

for word in text.split():
  count[word]=counts.get(word,0)+1

print(counts)
