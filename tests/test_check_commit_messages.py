from __future__ import annotations

import unittest

from scripts.check_commit_messages import validate_message


class ValidateMessageTests(unittest.TestCase):
    def test_accepts_supported_types_and_optional_scope(self) -> None:
        valid_messages = (
            "feat(skills): add version control guidance",
            "fix: preserve Markdown line endings",
            "ci(git): validate pull request commits",
            "chore(deps): update development tooling",
        )

        for message in valid_messages:
            with self.subTest(message=message):
                self.assertEqual(validate_message(message), [])

    def test_accepts_breaking_markers(self) -> None:
        messages = (
            "feat(api)!: remove legacy endpoint",
            (
                "refactor(storage): replace the record format\n\n"
                "BREAKING CHANGE: existing records require migration"
            ),
            (
                "refactor(storage): replace the record format\n\n"
                "BREAKING-CHANGE: existing records require migration"
            ),
        )

        for message in messages:
            with self.subTest(message=message):
                self.assertEqual(validate_message(message), [])

    def test_rejects_missing_or_unsupported_type(self) -> None:
        for message in (
            "Add version control guidance",
            "feature: add version control guidance",
            "FEAT: add version control guidance",
        ):
            with self.subTest(message=message):
                self.assertTrue(validate_message(message))

    def test_rejects_invalid_scope(self) -> None:
        self.assertTrue(validate_message("feat(Git): add commit validation"))

    def test_requires_blank_line_before_body(self) -> None:
        errors = validate_message(
            "docs: explain commit types\nDescribe the repository policy."
        )

        self.assertIn("separate the header from the body with a blank line", errors)

    def test_rejects_overlong_header(self) -> None:
        errors = validate_message("docs: " + ("a" * 95))

        self.assertTrue(any("maximum is 100" in error for error in errors))

    def test_requires_breaking_change_description(self) -> None:
        errors = validate_message(
            "feat(api): update the public contract\n\nBREAKING CHANGE:"
        )

        self.assertIn(
            "a BREAKING CHANGE footer must include a description",
            errors,
        )


if __name__ == "__main__":
    unittest.main()
