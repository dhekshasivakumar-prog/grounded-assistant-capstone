import json
from pathlib import Path
from assistant import answer_question

BASE = Path(__file__).parent
cases = json.loads((BASE / "eval" / "evaluation_set.json").read_text(encoding="utf-8"))
results = []
passed = 0

for case in cases:
    actual = answer_question(case["question"])
    decision_ok = actual["decision"] == case["expected"]
    content_ok = case["must_contain"].lower() in actual["answer"].lower()
    ok = decision_ok and content_ok
    passed += int(ok)
    results.append({
        "id": case["id"],
        "question": case["question"],
        "expected_decision": case["expected"],
        "actual_decision": actual["decision"],
        "decision_pass": decision_ok,
        "content_pass": content_ok,
        "total_tokens_estimate": actual["total_tokens"],
        "result": "PASS" if ok else "FAIL"
    })

report = {
    "total_cases": len(results),
    "passed": passed,
    "failed": len(results) - passed,
    "pass_rate_percent": round(passed / len(results) * 100, 2),
    "token_estimate_method": "ceil(character_count / 4), approximate only",
    "estimated_api_cost_usd": 0.0,
    "results": results
}
out = BASE / "eval" / "evaluation_results.json"
out.write_text(json.dumps(report, indent=2), encoding="utf-8")
print(f"Evaluation: {passed}/{len(results)} passed ({report['pass_rate_percent']}%)")
print(f"Estimated API cost: $0.00 (no external model/API called)")
print(f"Detailed results saved to: {out}")
for row in results:
    print(f"{row['id']} {row['result']} | {row['actual_decision']} | tokens≈{row['total_tokens_estimate']}")
