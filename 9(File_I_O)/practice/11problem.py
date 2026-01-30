with open("9(File_I_O)/practice/old.txt","r") as f:
 content =  f.read()

with open("9(File_I_O)/practice/renamed_by_python.txt","w") as f:
  f.write(content)
