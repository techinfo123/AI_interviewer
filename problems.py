import random

PROBLEMS = [
    "Write a function to reverse a list.",
    "Check if a number is prime.",
    "Find the maximum element in an array.",
    "Reverse a string.",
    "Find the factorial of a number."
]

def get_problem():
    return random.choice(PROBLEMS)
