import json
import random
import time
import os

def load_questions(filepath):
    with open(filepath, 'r') as file:
        return json.load(file)
    
def select_category(quiz_data):
    print("\nAvailable Categories:")
    for idx, category in enumerate(quiz_data.keys(), 1):
        print(f"{idx}. {category.replace('_', ' ').title()}")
    
    while True:
        try:
            choice = int(input("\nEnter the number of your choice: "))
            categories = list(quiz_data.keys())
            if 1 <= choice <= len(categories):
                return categories[choice - 1]
            else:
                print("Invalid number. Please try again.")
        except ValueError:
            print("Please enter a valid number.")

def run_quiz():
    try:
        quiz_data = load_questions('quiz.json')
    except FileNotFoundError:
        print("Error: quiz.json file not found!")
        return
    chosen_category = select_category(quiz_data)
    questions = quiz_data[chosen_category]

    random.shuffle(questions)

    score = 0
    total_questions = len(questions)
    time_limit = 30 # Seconds per question

    print(f"\nStarting {chosen_category.replace('_', ' ').title()} Quiz...")
    print(f"You have {time_limit} seconds per question.\n")

    for index, q in enumerate(questions, 1):
        print(f"Q{index}: {q['question']}")
        for option in q['options']:
            print(f"  {option}")

        start_time = time.time()
        
    while True:
        try:
            user_input = input("\n answer: ").strip().upper()
            end_time = time.time()
            time_taken = round(end_time - start_time, 2)

            if user_input not in ['A', 'B', 'C', 'D']:
                raise ValueError("Invalid Option")

            if time_taken > time_limit:
                print(f"Time's up! You took {time_taken}s (Limit: {time_limit}s).")
            elif user_input == q['answer']:
                score += 1
            else:
                print(f" The answer is {q['answer']}.)\n")
            break

        except ValueError:
            print("Invalid input! Please enter only A, B, C, or D.\n")
        
        
    print(f"QUIZ OVER! Final Score: {score}/{total_questions}")
    
    percentage = (score / total_questions) * 100
    if percentage == 100:
        print("Feedback:EXCELLENT!")
    elif percentage >= 50:
        print("Feedback:GOOD.")
    else:
        print("Feedback:TRY AGAIN.")

if __name__ == "__main__":
    run_quiz()