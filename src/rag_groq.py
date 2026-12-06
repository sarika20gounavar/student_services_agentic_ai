import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq

load_dotenv()
api_key = os.getenv("GROQ_API_KEY")
if not api_key:
    raise ValueError("GROQ_API_KEY is missing! Check your .env file.")

client = Groq(api_key=api_key)

# Load the unified college policy document
policy_text = Path("data/college_policy.txt").read_text(encoding="utf-8")

question = input("Ask a college policy question: ")

system_instruction = (
    "You are a college policy assistant. "
    "Answer ONLY using the policy document provided by the user. "
    "If the answer is not present in the document, reply exactly: "
    '"I don\'t know. Please contact college staff."'
)

user_prompt = f"""COLLEGE POLICY DOCUMENT:
{policy_text}

STUDENT QUESTION:
{question}"""

response = client.chat.completions.create(
    model="openai/gpt-oss-20b",
    messages=[
        {"role": "system", "content": system_instruction},
        {"role": "user", "content": user_prompt},
    ],
)

print("\nANSWER:")
print(response.choices[0].message.content)