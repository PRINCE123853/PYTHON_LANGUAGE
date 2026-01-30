def sum_of_natural_number(n):
  # A= (n*(n+1))/2
  if(n==1): # jaruri hai kyuki base condition matlab yaha se start hoga -ve me nhi jayega
    return 1
  return sum_of_natural_number(n-1) + n

n = int(input("enter the number n: "))
print(sum_of_natural_number(n))