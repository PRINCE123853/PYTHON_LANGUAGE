# with seeing pattern analysis reduce no of line


import random

computer = random.choice([-1,0,1])
youstr = input("enter your choice : ")
youDict = {"s" : 1 , "w" : -1 , "g" : 0}
reverseDict = {1 : "Snake", -1 : "water", 0 : "Gun"}


you = youDict[youstr]

print(f"You chose {reverseDict[you]} \n Computer chose {reverseDict[computer]}")


if(computer == you):
  print("draw")

else:
  if((computer - you) == -1 or (computer - you)== 2):
   print("you lose")
  else:
   print("you win")
   

   """
   else:
  if(computer == -1 and you ==1): # -2
   print("you win!")

  elif(computer == -1 and you ==0): #-1
   print("you lose!")

  elif(computer == 1 and you == -1): #2
   print("you lose!")

  elif(computer ==  1 and you ==0): #1
   print("you win!")

  elif(computer == 0 and you == -1): #1
   print("you win!")

  elif(computer == 0 and you == 1): #-1
   print("you lose!")

  else:
   print("something wrong!")
   """