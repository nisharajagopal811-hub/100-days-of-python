start =int(input("Start:"))
end=int(input("End:"))

for n in range(max(2,start),end+1):
  if all(n%i !=0 for i in range(2,int(n**0.5)+1)):
    print(n,end=" ")
