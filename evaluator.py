from llm import call_llm

def evaluate(problem, code, output):
    prompt = f"""
You are a technical interviewer.

Problem:
{problem}

Candidate Code:
{code}

Program Output:
{output}

Evaluate the solution based on:
- Correctness
- Time Complexity
- Edge Cases
- Code Quality
- Improvements

Give detailed feedback.
"""

    return call_llm(prompt)
