f  = open("9(File_I_O)/file.txt")
data = f.read()
print(data)
f.close()


# this can be write like below , fayada hai ki alag se close karne ka jarurat nhi hai
with open("9(File_I_O)/file.txt") as f:
  print(f.read())
