"""Unit tests for the functions and functions_with_errors modules."""

import unittest

import functions
import functions_with_errors


class FunctionsTestsMixin:
    """Shared tests that are run against the module set in a subclass."""

    module = None

    def test_greeting_by_name(self):
        """greeting_by_name(name)"""
        self.assertEqual(self.module.greeting_by_name("Anna"), "Hello Anna!")

    def test_get_symbol_position_incorrect_symbol(self):
        """get_symbol_position(text, symbol) when symbol incorrect"""
        self.assertEqual(
            self.module.get_symbol_position("Python", "th"),
            "Error! Symbol can be string with only one letter",
        )

    def test_get_symbol_position_success(self):
        """get_symbol_position(text, symbol) with success"""
        self.assertEqual(self.module.get_symbol_position("Python", "P"), 1)
        self.assertEqual(self.module.get_symbol_position("Python", "n"), 6)

    def test_get_symbol_position_not_found(self):
        """get_symbol_position(text, symbol) when symbol was not found"""
        self.assertEqual(
            self.module.get_symbol_position("Python", "z"), "Not found"
        )

    def test_merge_dict1_immutability(self):
        """merge(dict1, dict2) dict1 immutability"""
        dict1 = {"a": 1, "b": 2}
        self.module.merge(dict1, {"b": 3, "c": 4})
        self.assertEqual(dict1, {"a": 1, "b": 2})

    def test_merge_dict2_immutability(self):
        """merge(dict1, dict2) dict2 immutability"""
        dict2 = {"b": 3, "c": 4}
        self.module.merge({"a": 1, "b": 2}, dict2)
        self.assertEqual(dict2, {"b": 3, "c": 4})

    def test_merge(self):
        """merge(dict1, dict2)"""
        self.assertEqual(
            self.module.merge({"a": 1, "b": 2}, {"b": 3, "c": 4}),
            {"a": 1, "b": 3, "c": 4},
        )


class TestFunctions(FunctionsTestsMixin, unittest.TestCase):
    """Tests for the correct functions."""

    module = functions


class TestFunctionsWithErrors(FunctionsTestsMixin, unittest.TestCase):
    """Tests for the functions with mistakes."""

    module = functions_with_errors


class ReportResult(unittest.TestResult):
    """Test result that prints one line for every test."""

    def addSuccess(self, test):
        """Print a message for a passed test."""
        super().addSuccess(test)
        print(f"Test {test.shortDescription()} is Passed")

    def addFailure(self, test, err):
        """Print a message for a failed test."""
        super().addFailure(test, err)
        print(f"Test {test.shortDescription()} is Failed")

    def addError(self, test, err):
        """Print a message for a test with an unexpected error."""
        super().addError(test, err)
        print(f"Test {test.shortDescription()} is Failed")


def main():
    """Run the tests for both modules and print the report."""
    for test_case in (TestFunctions, TestFunctionsWithErrors):
        print(f"--- {test_case.module.__name__} ---")
        suite = unittest.defaultTestLoader.loadTestsFromTestCase(test_case)
        suite.run(ReportResult())
        print()


if __name__ == "__main__":
    main()
