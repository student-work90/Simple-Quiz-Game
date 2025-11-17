import random

quiz_questions = [
    {
        "question": "What is the capital of France?",
        "options": ["A) London", "B) Berlin", "C) Paris", "D) Madrid"],
        "answer": "C"
    },
    {
        "question": "Which planet is known as the Red Planet?",
        "options": ["A) Venus", "B) Mars", "C) Jupiter", "D) Saturn"],
        "answer": "B"
    },
    {
        "question": "What is 7 x 8?",
        "options": ["A) 54", "B) 56", "C) 64", "D) 48"],
        "answer": "B"
    },
    {
        "question": "Who wrote 'Romeo and Juliet'?",
        "options": ["A) Charles Dickens", "B) Mark Twain", "C) William Shakespeare", "D) Jane Austen"],
        "answer": "C"
    },
    {
        "question": "What is the largest ocean on Earth?",
        "options": ["A) Atlantic Ocean", "B) Indian Ocean", "C) Arctic Ocean", "D) Pacific Ocean"],
        "answer": "D"
    },
    {
        "question": "Which programming language is known for data science?",
        "options": ["A) Java", "B) Python", "C) C++", "D) Ruby"],
        "answer": "B"
    }
]

def display_question(q_dict, q_num):
    print(f"\nQuestion {q_num}: {q_dict['question']}")
    for option in q_dict['options']:
        print(option)

def play_quiz():
    print("=" * 50)
    print("Welcome to the Quiz Game!")
    print("=" * 50)
    print("\nAnswer each question by typing A, B, C, or D")
    print(f"Total Questions: {len(quiz_questions)}\n")
    
    score = 0
    results = []
    
    questions = quiz_questions.copy()
    random.shuffle(questions)
    
    for i, q in enumerate(questions, 1):
        display_question(q, i)
        
        while True:
            user_answer = input("\nYour answer: ").strip().upper()
            if user_answer in ['A', 'B', 'C', 'D']:
                break
            print("Invalid input! Please enter A, B, C, or D.")
        
        if user_answer == q['answer']:
            print("✓ Correct!")
            score += 1
            results.append({"question": q['question'], "correct": True})
        else:
            print(f"✗ Wrong! The correct answer was {q['answer']}")
            results.append({"question": q['question'], "correct": False})
    
    print("\n" + "=" * 50)
    print("QUIZ COMPLETED!")
    print("=" * 50)
    print(f"\nYour Score: {score}/{len(questions)}")
    print(f"Percentage: {(score/len(questions)*100):.1f}%")
    
    percentage = (score/len(questions)*100)
    if percentage == 100:
        print("\n🏆 Perfect score! Excellent work!")
    elif percentage >= 80:
        print("\n🌟 Great job! You did very well!")
    elif percentage >= 60:
        print("\n👍 Good effort! Keep practicing!")
    else:
        print("\n📚 Keep studying! You'll do better next time!")
    
    print("\n--- Summary ---")
    for i, result in enumerate(results, 1):
        status = "✓" if result['correct'] else "✗"
        print(f"{status} Q{i}: {result['question'][:40]}...")
    
    print("\n" + "=" * 50)
    play_again = input("\nWould you like to play again? (yes/no): ").strip().lower()
    if play_again in ['yes', 'y']:
        play_quiz()
    else:
        print("\nThanks for playing! Goodbye! 👋")

if __name__ == "__main__":
    play_quiz()