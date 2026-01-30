class Programmer:
  company = "Microsoft"
  def __init__(self, name , salary , pin_code):
    self.name=name
    self.salary=salary
    self.pincode=pin_code

p = Programmer("prince", 120000 , 843121)
print(p.name,p.salary,p.pincode,p.company)
r = Programmer("Rohan", 120000 , 843121)
print(r.name,r.salary,r.pincode,r.company)