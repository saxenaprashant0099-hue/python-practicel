secret = 8
guess = 0
while guess != secret:
    guess = int(input("guess the number:"))

    if guess == secret:
        print("correct guess!")
    elif guess<secret:
      print("too low!")
    else:
       print("too high!")
 

