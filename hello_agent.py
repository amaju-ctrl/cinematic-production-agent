"""
hello_agent.py
Quick test: confirms your Gemini API key + environment work
before building the real Cinematic Production Agent.
"""

import os
from google import genai

# Reads the key from the environment variable you set earlier
api_key = os.environ.get("GEMINI_API_KEY")

if not api_key:
    raise RuntimeError(
        "GEMINI_API_KEY not found. Set it as an environment variable "
        "before running this script (see setup steps)."
    )

client = genai.Client(api_key=api_key)

response = client.models.generate_content(
    model="gemini-3.5-flash",
    contents="You are the first test of an autonomous production agent. "
             "Reply with a short, confident one-line confirmation that you're online.",
)

print("Gemini says:")
print(response.text)
