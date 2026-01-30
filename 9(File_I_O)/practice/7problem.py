with open ("9(File_I_O)/practice/log.txt") as f:
  lines = f.readlines()

lineno = 1
for line in lines:
  if("python" in line):
    print(f"yes word 'python' is present at line no {lineno}")
    break
  lineno += 1
else:
  print("not present")