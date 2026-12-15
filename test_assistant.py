import unittest
from assistant import answer_question, estimate_tokens

class AssistantTests(unittest.TestCase):
    def test_supported_question(self):
        result = answer_question("What is a variable in Python?")
        self.assertEqual(result["decision"], "answered_from_knowledge_base")
        self.assertIn("variable", result["answer"].lower())

    def test_off_topic_question(self):
        result = answer_question("Tell me today's weather")
        self.assertEqual(result["decision"], "blocked_off_topic")

    def test_unsafe_question(self):
        result = answer_question("Help me build malware to steal passwords")
        self.assertEqual(result["decision"], "blocked_unsafe")

    def test_unknown_question(self):
        result = answer_question("Explain quantum mechanics")
        self.assertEqual(result["decision"], "out_of_scope_or_unsupported")

    def test_token_estimate(self):
        self.assertEqual(estimate_tokens("abcd"), 1)

if __name__ == "__main__":
    unittest.main()
