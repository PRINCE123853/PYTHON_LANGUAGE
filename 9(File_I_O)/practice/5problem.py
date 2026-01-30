words = ["Donkey","bad","ganda"]

with open("9(File_I_O)/practice/file.txt", "r") as f:
  content = f.read()

for word in words:
 content = content.replace(word ,"#"*len(word))

with open("9(File_I_O)/practice/file.txt", "w") as f:
  f.write(content)