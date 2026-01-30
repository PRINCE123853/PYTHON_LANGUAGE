import random

class Train:
  def __init__(slf, trainNo):
    slf.trainNo = trainNo

  def book(prince , fro , to):
    print(f"Ticket is booked in train no: {prince.trainNo} from {fro} to {to}")

  def getStatus(self):
     print(F"Train no: {self.trainNo} is running on time")

  def getFare(self , fro , to):
     print(f"Ticket fare in train no: {self.trainNo} from {fro} to {to} is {random.randint(222,5555)}")
t = Train(12399)
t.book("rampur", "Delhi")
t.getStatus()
t.getFare("rampur", "Delhi")