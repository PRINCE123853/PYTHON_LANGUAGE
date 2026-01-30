word = "Donkey"

with open("9(File_I_O)/practice/file.txt", "r") as f:
  content = f.read()

contentnew = content.replace(word ,"######")

with open("9(File_I_O)/practice/file.txt", "w") as f:
  content = f.write(contentnew)