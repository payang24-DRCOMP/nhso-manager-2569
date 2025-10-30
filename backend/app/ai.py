import os, openai

client = openai.OpenAI(
    api_key=os.getenv("GROK_API_KEY"),
    base_url="https://api.x.ai/v1" if os.getenv("AI_PROVIDER") == "grok" else None
)

def ask_llm(prompt: str):
    resp = client.chat.completions.create(
        model="grok-beta" if os.getenv("AI_PROVIDER") == "grok" else "gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.3
    )
    return resp.choices[0].message.content