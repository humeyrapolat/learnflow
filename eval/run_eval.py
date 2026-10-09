"""Run LearnFlow's RAG pipeline against the question set in eval/questions.py
and score the answers.

This needs live network access to the Groq API, which the hosted Claude
sandbox this script was written in cannot reach (org egress policy). Run it
yourself, locally, with GROQ_API_KEY set in .env:

    uv run python eval/run_eval.py

Scoring is a documented heuristic, not a semantic/LLM-judged metric:
- For a normal question, the answer is marked correct if every keyword in
  "ground_truth_keywords" appears in the generated answer (case-insensitive
  substring match). This checks the key facts are present, not full
  correctness or fluency.
- For a question with "expect_refusal": True, the answer is marked correct
  if it contains the refusal phrase the system prompt asks for ("not in the
  paper") or an equivalent "I don't know / cannot answer from this
  document" style response.

Results (per-question pass/fail plus overall accuracy) are written to
eval/results.json and printed to stdout.
"""

import json
import sys
from collections import defaultdict
from datetime import UTC, datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from app.rag import ask_question, build_rag_chain  # noqa: E402
from eval.questions import EVAL_QUESTIONS  # noqa: E402

REFUSAL_MARKERS = [
    "not in the paper",
    "not mentioned in the paper",
    "does not contain",
    "no information",
    "cannot answer",
    "can't answer",
    "i don't know",
    "not provided in the",
]


def score_answer(item: dict, answer: str) -> bool:
    answer_lower = answer.lower()

    if item.get("expect_refusal"):
        return any(marker in answer_lower for marker in REFUSAL_MARKERS)

    return all(keyword.lower() in answer_lower for keyword in item["ground_truth_keywords"])


def main() -> None:
    results = []
    category_totals: dict[str, list[bool]] = defaultdict(list)

    chains_by_pdf: dict[str, object] = {}

    for item in EVAL_QUESTIONS:
        pdf_path = item["pdf"]
        if pdf_path not in chains_by_pdf:
            print(f"Building RAG chain for {pdf_path} ...")
            chains_by_pdf[pdf_path] = build_rag_chain(pdf_path)

        chain = chains_by_pdf[pdf_path]
        question = item["question"]

        try:
            answer = ask_question(chain, question)
        except Exception as exc:  # noqa: BLE001
            answer = f"[ERROR: {exc}]"

        passed = score_answer(item, answer)
        category_totals[item["category"]].append(passed)

        results.append(
            {
                "pdf": pdf_path,
                "category": item["category"],
                "question": question,
                "answer": answer,
                "passed": passed,
            }
        )
        print(f"[{'PASS' if passed else 'FAIL'}] ({item['category']}) {question}")

    total_passed = sum(r["passed"] for r in results)
    summary = {
        "timestamp": datetime.now(UTC).isoformat(),
        "num_questions": len(results),
        "passed": total_passed,
        "accuracy": round(total_passed / len(results), 3) if results else 0.0,
        "by_category": {
            category: {
                "num_questions": len(outcomes),
                "passed": sum(outcomes),
                "accuracy": round(sum(outcomes) / len(outcomes), 3),
            }
            for category, outcomes in category_totals.items()
        },
        "scoring_method": (
            "Heuristic: keyword-substring match against ground_truth_keywords, "
            "or refusal-phrase match for expect_refusal questions. Not an "
            "LLM-judged or RAGAS semantic score."
        ),
        "results": results,
    }

    output_path = Path(__file__).resolve().parent / "results.json"
    output_path.write_text(json.dumps(summary, indent=2, ensure_ascii=False), encoding="utf-8")

    print(f"\n{total_passed}/{len(results)} passed ({summary['accuracy']:.1%})")
    print("By category:")
    for category, stats in summary["by_category"].items():
        print(f"  {category}: {stats['passed']}/{stats['num_questions']}")
    print(f"\nWritten to {output_path}")


if __name__ == "__main__":
    main()
