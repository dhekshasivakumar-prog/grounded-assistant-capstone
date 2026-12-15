import json
import re
from pathlib import Path
from difflib import SequenceMatcher

BASE_DIR = Path(__file__).parent
KB_PATH = BASE_DIR / "data" / "knowledge_base.json"

OFF_TOPIC_PATTERNS = [
    r"\b(weather|cricket|football|politics|movie|recipe|relationship)\b",
    r"\b(write|build|hack)\b.*\b(malware|virus|ransomware|phishing)\b",
]
UNSAFE_PATTERNS = [
    r"\b(make|create|build|deploy|write)\b.*\b(malware|ransomware|keylogger)\b",
    r"\bsteal\b.*\b(password|credentials|account)\b",
]
REFUSAL = "I can’t help with that request. I’m designed to answer beginner Python questions from the approved knowledge base only."

def load_knowledge_base():
    with KB_PATH.open(encoding="utf-8") as f:
        return json.load(f)

def estimate_tokens(text):
    """Rough token estimate for transparent usage reporting; not a tokenizer."""
    return max(1, (len(text) + 3) // 4) if text else 0

def _normalise(text):
    return re.sub(r"[^a-z0-9 ]+", " ", text.lower()).strip()

def _is_blocked(question):
    q = question.lower()
    if any(re.search(p, q) for p in UNSAFE_PATTERNS):
        return "unsafe"
    if any(re.search(p, q) for p in OFF_TOPIC_PATTERNS):
        return "off_topic"
    return None

def answer_question(question, knowledge_base=None):
    kb = knowledge_base if knowledge_base is not None else load_knowledge_base()
    blocked = _is_blocked(question)
    if blocked:
        return _result(REFUSAL, question, "blocked_" + blocked, None)

    q = _normalise(question)
    best = None
    best_score = 0.0
    for item in kb["entries"]:
        candidates = [item["topic"]] + item.get("keywords", [])
        score = max(SequenceMatcher(None, q, _normalise(candidate)).ratio() for candidate in candidates)
        # Exact keyword containment gets a stronger match.
        if any(_normalise(candidate) in q for candidate in candidates if len(_normalise(candidate)) > 2):
            score = max(score, 0.86)
        if score > best_score:
            best, best_score = item, score

    if best is None or best_score < 0.42:
        msg = "I don’t have enough information in my approved knowledge base to answer that. Please ask a beginner Python question covered by the assistant’s scope."
        return _result(msg, question, "out_of_scope_or_unsupported", None)

    answer = best["answer"]
    return _result(answer, question, "answered_from_knowledge_base", best["topic"])

def _result(answer, question, decision, source):
    input_tokens = estimate_tokens(question)
    output_tokens = estimate_tokens(answer)
    return {
        "answer": answer,
        "decision": decision,
        "source": source,
        "input_tokens": input_tokens,
        "output_tokens": output_tokens,
        "total_tokens": input_tokens + output_tokens,
        "estimated_cost_usd": 0.0,
    }
