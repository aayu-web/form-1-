print("welcome to the computer quiz!")
playing = input("do you want to play ?")
if playing.lower() == "yes":
    print("okay lets play the game ")
else:
   quit()
score = 0 
answer = input ("what does cpu stand for ? ")
if answer.lower() == "central processing unit":
    print("correct")
    score += 1
else:
    print("false")
answer = input ("what does gpu stand for ? ")
if answer.lower() == "graphics processing unit":
    print("correct")
    score += 1
else:
    print("false")
answer = input ("what does ram stand for ? ")
if answer.lower() == "random access memory":
    print("correct")
    score += 1 
else:
    print("false")
answer = input ("what does psu stand for ? ")
if answer.lower() == "power supply unit":
    print("correct")
    score += 1 
else:
    print("false")
print("You got" + str(score) + " questions correct")
if score >=3:
    print("you did really good")
else : print("you really need to improve your knowledge")