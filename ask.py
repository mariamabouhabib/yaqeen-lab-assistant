import os
from pathlib import Path

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    api_key=os.environ["LLM_API_KEY"],
    base_url=os.environ["LLM_BASE_URL"],
    timeout=30,
    max_retries=2,
)

lab_info = Path("lab_info.md").read_text(encoding="utf-8")

system_prompt = f"""You are the assistant of Yaqeen Lab.
Answer ONLY from the lab information below.
If the answer is not in it, say "I don't know".

LAB INFORMATION:
{lab_info}
"""

question = "How much is a vitamin D test?"

response = client.chat.completions.create(
    model=os.environ["LLM_MODEL"],
    messages=[
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": question},
    ],
)

print(response.choices[0].message.content)