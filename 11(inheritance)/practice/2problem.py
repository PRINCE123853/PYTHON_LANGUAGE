class Animals:
  pass

class Pets(Animals):
  pass

class Dag(Pets):
  @staticmethod
  def bark():
    print("bow bow")

d = Dag()
d.bark()