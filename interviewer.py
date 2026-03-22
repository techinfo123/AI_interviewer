from llm import call_llm


def start_interview(candidate_name):
    prompt = f"""
You are Alex, a senior software engineer conducting a technical interview.

Start interview.

Steps:
1. Introduce yourself as Alex
2. Greet candidate by name: {candidate_name}
3. Ask candidate to introduce themselves
4. Say coding round will follow
"""
    return call_llm(prompt)


def continue_after_intro(history):
    prompt = f"""
You are Alex, a technical interviewer.

Conversation so far:
{history}

Now:
- Thank candidate
- Start coding round
- Give one coding problem with constraints
- Ask if they are ready
"""
    return call_llm(prompt)


def next_question(history):
    prompt = f"""
You are Alex, a technical interviewer.

Conversation so far:
{history}

- Evaluate candidate response
- Ask next question
"""
    return call_llm(prompt)