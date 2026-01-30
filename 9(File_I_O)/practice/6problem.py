with open ("9(File_I_O)/practice/log.txt") as f:
  content = f.read()

if("python" in content):
  print("yes word 'python' is present")
else:
  print("not present")