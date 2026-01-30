class Employee:
  a=1

  @classmethod # "e" ka new value dalne ke baad bhi
  def show(cls):
    print(f"class attribute of a is {cls.a}")

  @property # "name" eak functiuon hai yaha jisme kuchh logic chalega but aeisa pratit karao ki ye property hai matlab agar "user dot name (e.fname, e.lname) karke print kare aur ye fuction ko cahalakr value return kar dega usme"
  def name(self):
    return f"{self.fname} {self.lname}"
  

  #REMEMBER PAHLE PROPERTY LIKHENGE AUR USKE BAAD SETTER KYUKI SETTER KO PAHLE SE BANA HUA PROPERTY CHAHIYE HOTA HAI JISME YE APNA VALUE DE

  # aur jab e.name=something dale to usko "value" me lekar uska first name aur last name kar de 
  @name.setter
  def name(self,value):
    self.fname = value.split(" ")[0]# split() --> ye value ke sare words ko eak string ke form me convert kar dega index wise
    self.lname = value.split(" ")[1]


e = Employee()
e.a = 45

e.name = "prince kr"
print(e.name)
print(e.fname)
print(e.lname)

e.show()

