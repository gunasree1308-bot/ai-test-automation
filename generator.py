#!/usr/bin/env python3
"""Draft functional cases from a user story without calling a model."""

import argparse
import json
import sys
from pathlib import Path

from validate import validate_cases


def _case(story_id, number, title, kind, steps, expected):
    return {
        "id": f"TC-{story_id}-{number:02d}",
        "title": title,
        "type": kind,
        "steps": steps,
        "expected": expected,
    }


def generate(story, story_id):
    text = " ".join(story.split())
    if not text:
        raise ValueError("story is empty")
    story_id = story_id.strip().upper()
    if not story_id:
        raise ValueError("story id is empty")

    low = text.lower()
    cases = [
        _case(
            story_id,
            1,
            "Happy path completes the story",
            "positive",
            [
                "Open the screen described in the story",
                "Carry out the main action with valid data",
                "Read the outcome on the screen",
            ],
            "The outcome named in the story is visible and no error is shown.",
        )
    ]

    def add(title, kind, steps, expected):
        cases.append(_case(story_id, len(cases) + 1, title, kind, steps, expected))

    if any(word in low for word in ("login", "log in", "sign in", "password")):
        add(
            "Blank password is rejected",
            "negative",
            [
                "Open the login form",
                "Enter a valid email and leave the password empty",
                "Submit the form",
            ],
            "The user stays on the login form and is told the password is required.",
        )
        add(
            "Wrong password is rejected",
            "negative",
            [
                "Open the login form",
                "Enter a valid email and a password that is not the account password",
                "Submit the form",
            ],
            "The user stays on the login form and is not shown the account.",
        )

    if "email" in low:
        add(
            "Empty email is rejected",
            "negative",
            [
                "Open the form",
                "Leave the email empty and fill the other required fields",
                "Submit the form",
            ],
            "The form does not submit and the email field is marked required.",
        )

    if "search" in low:
        add(
            "Search with no match shows an empty state",
            "negative",
            [
                "Open the catalogue",
                "Search for a phrase that matches nothing",
                "Read the results area",
            ],
            "The results area says nothing matched and the page stays usable.",
        )
        add(
            "Blank search does not break the page",
            "boundary",
            [
                "Open the catalogue",
                "Submit the search box with no text",
                "Read the catalogue",
            ],
            "The catalogue stays on screen. No error banner is shown.",
        )

    if "quantity" in low or "qty" in low:
        add(
            "Quantity of zero is rejected",
            "boundary",
            [
                "Open an order line",
                "Set the quantity to 0",
                "Try to continue",
            ],
            "The line is not accepted. The shopper is told the quantity must be at least 1.",
        )

    if "checkout" in low or "postal" in low:
        add(
            "Checkout blocks a missing required field",
            "negative",
            [
                "Add a valid item and open checkout",
                "Leave one required field empty",
                "Continue",
            ],
            "Checkout does not finish. The empty field is named in the error.",
        )

    problems = validate_cases(cases)
    if problems:
        raise RuntimeError("; ".join(problems))
    return cases


def main(argv):
    parser = argparse.ArgumentParser(description="Draft test cases from a user story")
    parser.add_argument("story", type=Path, help="Path to a text file with one story")
    parser.add_argument("--id", required=True, help="Short id used in case ids, such as LOGIN")
    parser.add_argument("--out", type=Path, help="Write JSON here. Prints to stdout when omitted")
    args = parser.parse_args(argv)

    story = args.story.read_text(encoding="utf-8")
    cases = generate(story, args.id)
    payload = json.dumps(cases, indent=2) + "\n"
    if args.out:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(payload, encoding="utf-8")
        print(f"wrote {len(cases)} cases to {args.out}")
    else:
        sys.stdout.write(payload)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
