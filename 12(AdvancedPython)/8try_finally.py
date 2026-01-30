try:
  a = int(input("hey , enter a number:"))
  print(a)
  
except Exception as e:
  print(e)

finally:#tabhi run ho jab try block right hoga 
  print("I am inside finally:")
#common sa dublt hai ki agar ye chalega hi to normally print likh dete hai na, but niche function bale example se ye pata chalta hia ki agar function ke case me return karne par normlly niche ka code nhi chalta hai but agar finally ke sath likhenge to return ke baad bhi chalega



"""

def main():
  try:
    a = int(input("hey , enter a number:"))
    print(a)
    return
  
  except Exception as e:
   print(e)
   return

  finally:#tabhi run ho jab try block right hoga 
   print("I am inside finally:")

main()


"""