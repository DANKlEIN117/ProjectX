








questions = ( "what is the last day of the week?  ",
              "Which is the last month of the year? ",
              "How many months are there in a year? ",
              "How many day are there in a week? ",
              "Which is the first month of the year")
options = (("A. Monday","B. Tuesday", "C. Wednesday", "D. Saturday"),
           ("A. January", "B. March", "C. September", "D. December"),
           ("A. 12", "B. 10", "C. 6", "D. 4"),
           ("A. 4", "B. 7", "C. 5", "D. 2"),
           ("A. February", "B. March", "C. January", "D. December"))
 
answers = ("D","D", "A", "B", "C")

score = 0
question_num = 0
guesses = []




for question in questions:
    print("-----------------------")
    print(question)
    for option in options[question_num]:
        print(option)

    guess = input("Enter (A, B, C or D): ").upper()
    guesses.append(guess)

    if guess == answers[question_num]:
        score += 1
        print("CORRECT")

    else:
        print("INCORRECT")
        print(f"{answers[question_num]} is the correct answer! ")
        

    question_num+=1

print("------------------------")
print("          SCORE         ")
print("------------------------")



score = int(score /len(questions) *100)
print(f" Your score is {score}%")

    
 