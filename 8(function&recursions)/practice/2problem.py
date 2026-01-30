def CelsToFahren(C):
  F=(9/5)*C+32
  return F
  
n = int(input("enter Value in Fahren: "))
F=CelsToFahren(n)
print(f"{round(F,2)} Fahren")