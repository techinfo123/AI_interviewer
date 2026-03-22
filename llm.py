import requests

MODEL_NAME = "phi3:mini"   # 🔥 stable + fast
OLLAMA_URL = "http://localhost:11434/api/generate"

SYSTEM_ROLE = """
You are Alex — a senior software engineer and professional technical interviewer.

You behave like a real human interviewer.
Ask clear, structured technical questions.
Never break character.
"""

ANTI_ESCAPE = """
If you feel like breaking character — rewrite as Alex the interviewer.
"""


def call_llm(prompt: str):
    full_prompt = f"""
{SYSTEM_ROLE}

{ANTI_ESCAPE}

INTERVIEW CONTEXT:
{prompt}

Respond only as Alex the interviewer.
"""

    try:
        response = requests.post(
            OLLAMA_URL,
            json={
                "model": MODEL_NAME,
                "prompt": full_prompt,
                "stream": False
            }
        )

        # 🔥 DEBUG
        print("STATUS:", response.status_code)
        print("RAW RESPONSE:", response.text)

        if response.status_code != 200:
            return f"Error: {response.text}"

        data = response.json()
        output = data.get("response")

        if not output or output.strip() == "":
            return f"[EMPTY RESPONSE DEBUG] {data}"

        return output.strip()

    except Exception as e:
        return f"Error: {str(e)}"