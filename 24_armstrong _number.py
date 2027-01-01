ot Argmentnum=int(input("Enter a non-negative number:"))
if num<0:
  print("Invalid input")
else:
  digits=str(num)
  total=sum(int(d)**len(digits) for d in digits)
  print("Armstrong"if total==num else "Not Armstrong")
