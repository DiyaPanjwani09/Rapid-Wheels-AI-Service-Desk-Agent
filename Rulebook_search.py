import json
import os
import math
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    api_key=os.getenv("GEMINI_API_KEY"),
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
)
MODEL = "gemini-embedding-001"
RULEBOOK = json.load(open("rulebook.json", encoding="utf-8"))

def words(text):
    out = []
    for w in text.lower().replace("—", " ").replace("-", " ").split():
        w = w.strip(".,;:()?!\"'“”‘’[]")
        if w != "":
           out.append(w)
    return out

WORDS = []
for section in RULEBOOK:
    WORDS.append(set(words(section["title"] + " " + section["text"])))


FILLER = {"the", "of", "is", "what", "can", "a", "an", "in", "to", "and", "for", "are", "was", "who"}

COUNT = {}
for section_words in WORDS:
    for w in section_words:
        COUNT[w] = COUNT.get(w, 0) + 1


def score(question, i):
    total = 0
    for w in set(words(question)):
        if w in WORDS[i] and w not in FILLER:
            total += 1 / COUNT[w]
    return total

def search(question, top=3):
    scored = []
    for i in range(len(RULEBOOK)):
        scored.append([score(question, i), i])
    scored.sort(reverse=True)
    found = []
    for s, i in scored[:top]:
        if s > 0:
            found.append(RULEBOOK[i])
    return found

SAVED = {}

def embed(text):
    if text not in SAVED:
        reply = client.embeddings.create(
            model="gemini-embedding-001",
            input=text
        )
        SAVED[text] = reply.data[0].embedding[:768]
    return SAVED[text]

def size(a):
    total = 0
    for x in a:
        total += x * x
    return math.sqrt(total)

def close(a, b):
    dot = 0
    for i in range(len(a)):
        dot = dot + a[i] * b[i]
    return dot / (size(a) * size(b))

def meaning_search(question, passages, top=3):
    q = embed(question)
    scored = []
    for i in range(len(passages)):
        scored.append([
            close(q, passages[i]["numbers"]), i
        ])
    scored.sort(reverse=True)
    found = []
    for s, i in scored[:top]:
        found.append(passages[i])
    return found

