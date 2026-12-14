
"""Small transparent RAG index. Each chunk has traceable source metadata."""
import json
import re
from pathlib import Path

def tokens(text):
    return set(re.findall(r"[a-z0-9]+", text.lower()))

class KnowledgeBase:
    def __init__(self, path):
        self.path = Path(path)
        self.records = json.loads(self.path.read_text(encoding="utf-8"))

    def retrieve(self, query, k=4):
        q = tokens(query)
        ranked = []
        for item in self.records:
            body = " ".join([item["title"], item["content"], item["tags"]])
            overlap = len(q & tokens(body))
            if overlap:
                ranked.append((overlap, item))
        ranked.sort(key=lambda pair: (-pair[0], pair[1]["id"]))
        return [dict(score=score, **item) for score, item in ranked[:k]]
