num=int(input("Enter a positive number:"))
total=sum(i for i in range(1,num) if num%i==0)
print("perfect" if num>0 and total== num else "Not perfect")
