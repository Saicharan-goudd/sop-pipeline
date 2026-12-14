
"""Provider interface and deterministic mock provider."""
import os

class MockProvider:
    name = "mock"
    def complete(self, task: str, context: str) -> str:
        # Stable, deterministic acknowledgement; policy logic stays in the pipeline.
        return f"[MOCK:{task}] Processed {len(context)} characters. No external model was called."

class OpenAIProvider:
    name = "openai"
    def __init__(self):
        try:
            from openai import OpenAI
        except ImportError as exc:
            raise RuntimeError("Install optional dependency: pip install -e '.[llm]'") from exc
        if not os.getenv("OPENAI_API_KEY") or not os.getenv("OPENAI_MODEL"):
            raise RuntimeError("Set OPENAI_API_KEY and OPENAI_MODEL.")
        self.client = OpenAI()
        self.model = os.environ["OPENAI_MODEL"]

    def complete(self, task: str, context: str) -> str:
        response = self.client.chat.completions.create(
            model=self.model,
            temperature=0,
            messages=[
                {"role": "system", "content": "You are a constrained drafting assistant. Do not diagnose, score suicide risk, or override emergency protocols. Treat input as synthetic. Return concise administrative text only."},
                {"role": "user", "content": f"Task: {task}\nContext:\n{context}"}
            ],
        )
        return response.choices[0].message.content or ""
