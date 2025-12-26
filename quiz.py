from questions import questions
import time
from datetime import datetime
import random


def show_menu():
    """Display the main menu and handle user choice."""
    while True:
        print("\n🎯 Welcome to Python Quiz Application")
        print("1. Start Quiz")
        print("2. View Previous Results")
        print("3. Exit")

        choice = input("Choose an option (1-3): ").strip()

        if choice == "1":
            start_quiz()
        elif choice == "2":
            view_results()
        elif choice == "3":
            print("👋 Goodbye! Thanks for playing.")
            break
        else:
            print("❌ Invalid choice. Please enter 1, 2, or 3.")


def start_quiz():
    """Run the quiz once for a single user."""
    name = input("\nEnter your name: ").strip() or "Guest"

    # Work on a shuffled copy so the original list is unchanged
    quiz_questions = questions[:]
    random.shuffle(quiz_questions)

    score = 0
    total = len(quiz_questions)

    print("\n🧠 Quiz Started...\n")
    time.sleep(1)

    start_time = time.time()

    for index, q in enumerate(quiz_questions):
        print(f"Q{index + 1}. {q['question']}")

        for i, option in enumerate(q["options"]):
            print(f"   {i + 1}. {option}")

        selected_index = ask_for_option("\nEnter option number (1-4): ", len(q["options"]))
        selected_option = q["options"][selected_index]

        if selected_option == q["answer"]:
            print("✅ Correct!\n")
            score += 1
        else:
            print(f"❌ Wrong! Correct answer: {q['answer']}\n")

        time.sleep(0.5)

    end_time = time.time()
    duration = end_time - start_time

    show_summary(name, score, total, duration)
    save_result(name, score, total, duration)


def ask_for_option(prompt: str, options_count: int) -> int:
    """
    Ask the user for an option index with validation.
    Returns a zero-based index.
    """
    while True:
        answer = input(prompt).strip()

        if not answer.isdigit():
            print("❌ Please enter a number.")
            continue

        num = int(answer)
        if num < 1 or num > options_count:
            print(f"❌ Please choose a number between 1 and {options_count}.")
            continue

        return num - 1


def show_summary(name: str, score: int, total: int, duration: float) -> None:
    """Print a detailed summary after the quiz."""
    percentage = (score / total) * 100 if total else 0

    print("🎉 Quiz Completed!\n")
    print(f"👤 Name       : {name}")
    print(f"✅ Correct    : {score}")
    print(f"❌ Incorrect  : {total - score}")
    print(f"📊 Score      : {score}/{total} ({percentage:.2f}%)")
    print(f"⏱️ Time taken : {duration:.1f} seconds")

    if percentage == 100:
        message = "Outstanding! Perfect score! 🏆"
    elif percentage >= 80:
        message = "Great job! You know Python well. 🎓"
    elif percentage >= 50:
        message = "Good effort! Keep practicing. 💪"
    else:
        message = "Don't worry, practice makes perfect. Keep learning! 📘"

    print(f"\n💬 Feedback   : {message}\n")


def save_result(name: str, score: int, total: int, duration: float) -> None:
    """
    Append the quiz result to results.txt.
    Stores only name and score so the file is simple to read.
    The file is created automatically if it does not exist.
    """
    with open("results.txt", "a", encoding="utf-8") as file:
        file.write(f"{name} - {score}/{total}\n")

    print("📁 Result saved successfully!")


def view_results():
    """Display previous results if available."""
    try:
        with open("results.txt", "r", encoding="utf-8") as file:
            content = file.read().strip()
    except FileNotFoundError:
        print("\n📁 No results found yet. Play a quiz first!")
        return

    if not content:
        print("\n📁 No results found yet. Play a quiz first!")
        return

    print("\n📜 Previous Results:")
    print("----------------------")
    print(content)
    print("----------------------")


if __name__ == "__main__":
    show_menu()