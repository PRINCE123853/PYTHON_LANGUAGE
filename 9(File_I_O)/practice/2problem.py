import random

def game():
  print("you are playing the game")
  score = random.randint(1,62)

  #Fetch the hoghscore
  with open("9(File_I_O)/practice/hi-score.txt") as f:
    highscore = f.read()
    if(highscore!=""):
      highscore = int(highscore)
    else:
      highscore =0

  print(f"Your score: {score}")
  if(score>highscore):
    #write this highscore to trhe file
    with open("9(File_I_O)/practice/hi-score.txt", "w") as f:
      f.write(str(score))

  return score


game()