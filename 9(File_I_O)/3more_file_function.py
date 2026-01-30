f = open("9(File_I_O)/file.txt")

# lines = f.readlines() # returns list of every lines
# print(lines , type(lines))





"""

line1 = f.readline()
print(line1 , type(line1))
line2 = f.readline()
print(line2 , type(line2))
line3 = f.readline()
print(line3 , type(line3))
line4 = f.readline()
print(line4 , type(line4))

# empty because on content at line 5 , ye tab tak dega jab tak rahega line , agar nhi hai to error nhi dega empty dega
line5 = f.readline()
print(line5 , type(line5))

"""


line = f.readline()
while(line != ""):
  print(line)
  line = f.readline()


f.close()