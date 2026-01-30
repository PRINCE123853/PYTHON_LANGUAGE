with open("9(File_I_O)/practice/poem.txt","r") as f:
  content1= f.read()

with open("9(File_I_O)/practice/log.txt","r") as f:
  content2 = f.read()

if(content1==content2):
  print("yes both are equal")
else:
  print("not equal")