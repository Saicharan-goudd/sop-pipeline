
import argparse, json
from pathlib import Path
from .knowledge import KnowledgeBase
from .providers import MockProvider, OpenAIProvider
from .agents import run_pipeline

def main():
    p = argparse.ArgumentParser(description="Mental Wellness Crisis Response SOP Pipeline")
    p.add_argument("--scenario", required=True, help="Path to synthetic scenario JSON")
    p.add_argument("--provider", choices=["mock", "openai"], default="mock")
    p.add_argument("--output", help="Optional output JSON path")
    p.add_argument("--knowledge-base", default="data/knowledge_base.json")
    args = p.parse_args()
    scenario = json.loads(Path(args.scenario).read_text(encoding="utf-8"))
    provider = MockProvider() if args.provider == "mock" else OpenAIProvider()
    result = run_pipeline(scenario, KnowledgeBase(args.knowledge_base), provider)
    rendered = json.dumps(result, indent=2, ensure_ascii=False)
    print(rendered)
    if args.output:
        out = Path(args.output)
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(rendered + "\n", encoding="utf-8")
        print(f"\nSaved: {out}")

if __name__ == "__main__":
    main()
