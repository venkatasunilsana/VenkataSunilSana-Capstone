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

def ask(question: str) -> str:
    start_time = time.perf_counter()

    """
    Send one question to the LLM and return the answer.
    """
    llm_response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "You are concise."},
            {"role": "user", "content": question},
        ],
        temperature=0.3,
    )

    end_time = time.perf_counter()
    
    print(f"Response time: {end_time - start_time:.2f} seconds")

    PRICE_IN, PRICE_OUT = 0.15, 0.60    # USD per 1M tokens for gpt-4o-mini: the list price when written; check the OpenAI pricing page
    cost = llm_response.usage.prompt_tokens * PRICE_IN / 1_000_000 + llm_response.usage.completion_tokens * PRICE_OUT / 1_000_000

    print(f"Cost: ${cost:.6f} for {llm_response.usage.prompt_tokens + llm_response.usage.completion_tokens} tokens")
    
    return llm_response.choices[0].message.content

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python src/hello_llm.py 'Your question here'")
        sys.exit(1)

    question = sys.argv[1]
    answer = ask(question)
    print("Answer:", answer)