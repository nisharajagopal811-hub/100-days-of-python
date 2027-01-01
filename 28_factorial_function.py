def factorial(n):
  return"Invalid input"
  result=1
  for i in range(1,n+1):
    result*=i
    return result

print(factorial(int(input("Enter a nmber:"))))
