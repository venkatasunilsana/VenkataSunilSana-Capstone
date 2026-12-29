"""
hello_llm.py — Your first OpenAI API call.

Run it from the repo root: python src/hello_llm.py "What is RAG in one sentence?
"""

import json
import os
import sys
import time
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()  # Load environment variables from .env file

print("Key loaded:", bool(os.getenv("OPENAI_API_KEY")))

client = OpenAI()

def ask(system_prompt: str, question: str):
    """
    Send one question to the LLM and return the answer.
    """
    return client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": question},
        ],
        temperature=0.3,
    )

if __name__ == "__main__1__":
    if len(sys.argv) < 2:
        print("Usage: python src/hello_llm.py 'Your question here'")
        sys.exit(1)

    question = sys.argv[1]
    llm_response = ask("You are a helpful assistant.", question)
    print("Answer:", llm_response.choices[0].message.content)

if __name__ == "__main__":
    PRICE_IN, PRICE_OUT = 0.15, 0.60

    for system_prompt, user_question in [
        ("You are concise.", "What is RAG in AI engineering?"),
        ("You are a helpful assistant.", "What is RAG in AI engineering?"),
        ("You are a poet.", "What is RAG in AI engineering ?"),
        ("You are an impatient expert.", "What is RAG in AI engineering ?"),
    ]:
        start_time = time.perf_counter()
        llm_response = ask(system_prompt, user_question)

        time_taken_seconds = time.perf_counter() - start_time
        tokens = llm_response.usage.prompt_tokens + llm_response.usage.completion_tokens
        cost = llm_response.usage.prompt_tokens * PRICE_IN / 1_000_000 + llm_response.usage.completion_tokens * PRICE_OUT / 1_000_000

        print(f"Question: {user_question}\nAnswer: {llm_response.choices[0].message.content}\nResponse time: {time_taken_seconds:.2f} seconds\nCost: ${cost:.6f} for {tokens} tokens\n")