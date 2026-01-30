f = open("9(File_I_O)/practice/poem.txt")
content = f.read()
if("prince" in content):
  print("word 'prince' is present in content")
else:
  print("word twinkle is not present")
  
f.close()