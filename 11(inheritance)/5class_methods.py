class Employee:
  a=1

  @classmethod # "e" ka new value dalne ke baad bhi
  def show(cls):
    print(f"class attribute of a is {cls.a}")

e = Employee()
e.a = 45

e.show()