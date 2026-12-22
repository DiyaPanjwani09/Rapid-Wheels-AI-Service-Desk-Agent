import json
import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI(
    api_key=os.getenv("GEMINI_API_KEY"),
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
)

with open("rulebook.json", "r", encoding="utf-8") as file:
    rules = json.load(file)

EMBEDDING_CACHE = {}

def embed(text):
    if text not in EMBEDDING_CACHE:
        response = client.embeddings.create(
            model="gemini-embedding-001",
            input=text,
        )
        # Slice to 768 dimensions and round to 5 decimals
        EMBEDDING_CACHE[text] = [round(x, 5) for x in response.data[0].embedding[:768]]
    return EMBEDDING_CACHE[text]

rules_embeddings = []

for rule in rules:
    rule_id = rule.get("id", "")
    title = rule.get("title", "")
    body = rule.get("text", "")
    embed_text = f"Title: {title}\nText: {body}"

    rules_embeddings.append({
        "id": rule_id,
        "title": title,
        "text": body,
        "numbers": embed(embed_text),
    })

with open("rulebook.json", "w", encoding="utf-8") as file:
    json.dump(rules_embeddings, file, indent=2, ensure_ascii=False)

print(f"Created embeddings for {len(rules_embeddings)} rules.")
print("Embedding dimensions:", len(rules_embeddings[0]["numbers"]))