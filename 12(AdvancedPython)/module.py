# def myFunc():
#   print("Hello world:")

# myFunc()
# print(__name__) # output : __main__, matlab module bale is file ko isi isi file se run kiya hai



def myFunc():
  print("Hello world:")

if __name__ == "__main__": # this will restrict run from another file. but not above code will restrict
  print("directly from this file")
  myFunc()
  print(__name__) 