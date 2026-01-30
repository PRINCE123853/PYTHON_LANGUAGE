a = int(input("enter your age:"))

#if statement number :1
if(a%2==0):
  print("a is even")
#if staememnt no:2
if(a>=18):
  print("you are able to vote")
elif(a<0):
  print("you are entering invalid age")

elif(a==0):
  print("you are entering 0")

else:
  print("you are below the age of consent")

print("end of program")