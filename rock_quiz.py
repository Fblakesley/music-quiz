import json 
import random
import datetime


def run_quiz():
    
    n=input("How many questions? 5, 10, or 15: ").strip()
    while not n in ("5", "10", "15"):
        n=input("Enter 5, 10, or 15: ").strip()
        
    n=int(n)    
    
    questions=[]
    count = 0

    try:
        with open("quiz.json", "r") as file:
            quiz = json.load(file)
        for item in quiz:
            questions.append(item)
                      
    except FileNotFoundError:
        print("Error: File Not Found.")      
        
    quiz = random.sample(questions, k=n)     
    
    for item in quiz: 
        print(item["question"])
        print(item["options"])
        answer=input("Enter your answer: ").strip().lower()
        while not answer in ("a", "b", "c", "d"):
            answer=input("Enter your answer: ").strip().lower()    
        correct = item["answer"]
        if answer == correct.lower():
            print("Correct!")
            count = count + 1
        else:
            print(f"Wrong! The answer was {correct}")    
                
    print(f"Your score: {count}/{n}. Well done!")            
    return count, n 
        
                 
        
def save_results(score, total):
    
    date = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    my_results = {
       "date": date,
       "score": score,
       "total": total     
    } 
    
    try:
        with open("results.json", "r") as file:
            results = json.load(file)
            results.append([my_results])
        with open("results.json", "w") as file:
            json.dump(results, file, indent=4)
        
    except (FileNotFoundError, json.JSONDecodeError):
        with open("results.json", "w") as file:
            json.dump([my_results], file, indent=4)
    
            
def menu():
    
    print("Welcome to the 90s rock quiz!")
    
    run = "y"
    
    while run == "y":
        score, total = run_quiz()
        save_results(score, total)
        
        run=input("Play again? y/n: ").lower().strip()
        if run == "n":
            break
        if not run in ("y", "n"):
            run=input("Please enter y or n: ")
                
   
                
menu()              
        
    