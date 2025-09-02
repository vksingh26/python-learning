"""
Math Puzzle Challenge
- Practice recursion, enumerate, lambda, file operations, custom exceptions
- Strengthens loops, conditionals, typecasting, dict, list, tuple
"""

import math
import random


def factorial_recursive(n: int) -> int:
    """Recursively calculate factorial."""
    if n == 0 or n == 1:
        return 1
    return n * factorial_recursive(n - 1)

def number_game():
    filename = "math_puzzle_scores.txt"
    print("***** Welcome to Math Puzzle Challenge! *****")

    score = 0
    questions = [
        ("Factorial", lambda n: factorial_recursive(n)),
        ("Square", lambda n: n**2),
        ("Cube", lambda n: n**3),
        ("Square Root", lambda n: round(math.sqrt(n), 2)),
    ]

    for i, (qtype, func) in enumerate(questions, start=1):
        num = random.randint(2, 10)
        correct = func(num)

        try:
            ans = float(input(f"\nQ{i}. What is {qtype} of {num}? "))
            if math.isclose(ans, correct, rel_tol=0.001):
                print("✅ Correct!")
                score += 1
            else:
                print(f"❌ Wrong! Correct Answer: {correct}")
        except ValueError:
            print("⚠️ Invalid input! Numbers only.")

    # Save result
    with open(filename, "a") as f:
        f.write(f"Score: {score}/{len(questions)}\n")

    print(f"\nFinal Score: {score}/{len(questions)}")

    # Show previous records
    with open(filename, "r") as f:
        print("\n📂 Score Records:")
        for idx, line in enumerate(f, start=1):
            print(f"{idx}. {line.strip()}")


if __name__ == "__main__":
    number_game()