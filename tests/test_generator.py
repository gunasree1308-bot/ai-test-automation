import json
import unittest
from pathlib import Path

from generator import generate
from validate import validate_cases

ROOT = Path(__file__).resolve().parents[1]


class GeneratorTest(unittest.TestCase):
    def test_login_story_includes_password_failures(self):
        story = (ROOT / "stories" / "login.txt").read_text(encoding="utf-8")
        cases = generate(story, "login")
        titles = [case["title"] for case in cases]
        kinds = {case["type"] for case in cases}
        self.assertEqual(cases[0]["id"], "TC-LOGIN-01")
        self.assertIn("Blank password is rejected", titles)
        self.assertIn("Wrong password is rejected", titles)
        self.assertIn("negative", kinds)
        self.assertEqual(validate_cases(cases), [])

    def test_checkout_story_includes_search_and_quantity(self):
        story = (ROOT / "stories" / "checkout.txt").read_text(encoding="utf-8")
        cases = generate(story, "CHECKOUT")
        titles = [case["title"] for case in cases]
        self.assertIn("Search with no match shows an empty state", titles)
        self.assertIn("Quantity of zero is rejected", titles)
        self.assertIn("Checkout blocks a missing required field", titles)
        self.assertEqual(validate_cases(cases), [])

    def test_validator_rejects_a_case_with_no_steps(self):
        problems = validate_cases([
            {
                "id": "TC-X-01",
                "title": "Broken case",
                "type": "positive",
                "steps": [],
                "expected": "Something happens",
            }
        ])
        self.assertTrue(any("step" in problem for problem in problems))

    def test_saved_samples_match_the_generator(self):
        for story_name, story_id, out_name in (
            ("login.txt", "LOGIN", "login.json"),
            ("checkout.txt", "CHECKOUT", "checkout.json"),
        ):
            story = (ROOT / "stories" / story_name).read_text(encoding="utf-8")
            expected = json.loads((ROOT / "generated" / out_name).read_text(encoding="utf-8"))
            self.assertEqual(generate(story, story_id), expected)


if __name__ == "__main__":
    unittest.main()
