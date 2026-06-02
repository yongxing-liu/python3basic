# -*- coding: utf-8 -*-
"""Tests for the ten/ module (regex chapter)."""

import sys
import os
import re
import unittest
from unittest.mock import patch

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


class TestRegexConvert(unittest.TestCase):
    """Tests for ten/c14.py – convert() regex callback."""

    def _import_module(self):
        sys.path.insert(0, os.path.join(ROOT, "ten"))
        try:
            with patch("builtins.print"):
                import importlib
                mod = importlib.import_module("c14")
                importlib.reload(mod)
            return mod
        finally:
            sys.path.pop(0)

    def test_convert_wraps_match(self):
        mod = self._import_module()
        language = "PythonC#JavaC#PHPC#"
        result = re.sub("C#", mod.convert, language)
        self.assertEqual(result, "Python!!C#!!Java!!C#!!PHP!!C#!!")

    def test_convert_no_match(self):
        mod = self._import_module()
        language = "PythonJavaPHP"
        result = re.sub("C#", mod.convert, language)
        self.assertEqual(result, "PythonJavaPHP")

    def test_convert_single_match(self):
        mod = self._import_module()
        result = re.sub("C#", mod.convert, "C#")
        self.assertEqual(result, "!!C#!!")


class TestRegexConvertConditional(unittest.TestCase):
    """Tests for ten/c15.py – convert() with conditional logic."""

    def _import_module(self):
        sys.path.insert(0, os.path.join(ROOT, "ten"))
        try:
            with patch("builtins.print"):
                import importlib
                mod = importlib.import_module("c15")
                importlib.reload(mod)
            return mod
        finally:
            sys.path.pop(0)

    def test_convert_digits_gte_6(self):
        mod = self._import_module()
        result = re.sub(r"\d", mod.convert, "A83C3721D86")
        self.assertEqual(result, "A90C0900D99")

    def test_convert_all_high_digits(self):
        mod = self._import_module()
        result = re.sub(r"\d", mod.convert, "999")
        self.assertEqual(result, "999")

    def test_convert_all_low_digits(self):
        mod = self._import_module()
        result = re.sub(r"\d", mod.convert, "012")
        self.assertEqual(result, "000")

    def test_convert_boundary_value_6(self):
        mod = self._import_module()
        result = re.sub(r"\d", mod.convert, "6")
        self.assertEqual(result, "9")

    def test_convert_boundary_value_5(self):
        mod = self._import_module()
        result = re.sub(r"\d", mod.convert, "5")
        self.assertEqual(result, "0")

    def test_convert_no_digits(self):
        mod = self._import_module()
        result = re.sub(r"\d", mod.convert, "ABC")
        self.assertEqual(result, "ABC")


class TestRegexPatterns(unittest.TestCase):
    """Tests for regex patterns demonstrated in the ten/ module."""

    def test_findall_literal(self):
        """ten/c2.py pattern – literal string search."""
        a = "C0C++7Java8C#9Python6Javascript"
        r = re.findall("Python", a)
        self.assertEqual(r, ["Python"])

    def test_findall_no_match(self):
        a = "C0C++7Java8C#9Python6Javascript"
        r = re.findall("PHP", a)
        self.assertEqual(r, [])

    def test_findall_digit_metachar(self):
        """ten/c3.py pattern – \\d digit matching."""
        a = "C0C++7Java8C#9Python6Javascript"
        r = re.findall(r"\d", a)
        self.assertEqual(r, ["0", "7", "8", "9", "6"])

    def test_findall_non_digit(self):
        """ten/c3.py pattern – \\D non-digit matching."""
        a = "C0C++7Java8C#9Python6Javascript"
        r = re.findall(r"\D", a)
        self.assertNotIn("0", r)
        self.assertIn("C", r)

    def test_character_set(self):
        """ten/c7.py pattern – character set [c-f]."""
        s = "abc,acc,adc,aec,afc,ahc"
        r = re.findall("a[c-f]c", s)
        self.assertEqual(r, ["acc", "adc", "aec", "afc"])

    def test_quantifier_optional(self):
        """ten/c8.py pattern – ? quantifier."""
        a = "pytho0python1pythonn2"
        r = re.findall("python?", a)
        self.assertEqual(r, ["pytho", "python", "python"])

    def test_boundary_end(self):
        """ten/c9.py pattern – $ end boundary."""
        qq = "100000001"
        r = re.findall(r"000$", qq)
        self.assertEqual(r, [])
        r2 = re.findall(r"001$", qq)
        self.assertEqual(r2, ["001"])

    def test_group(self):
        """ten/c12.py pattern – groups."""
        a = "PythonPythonPythonPythonPython"
        r = re.findall(r"(Python){3}(JS)", a)
        self.assertEqual(r, [])

    def test_case_insensitive(self):
        """ten/c13.py pattern – re.I flag."""
        language = "PythonC#\nJavaPHP"
        r = re.findall(r"c#.{1}", language, re.I | re.S)
        self.assertEqual(r, ["C#\n"])

    def test_search_vs_match(self):
        """ten/c16.py pattern – match vs search."""
        s = "83C72D1D8E67"
        r_match = re.match(r"\d", s)
        self.assertIsNotNone(r_match)
        self.assertEqual(r_match.group(), "8")
        r_search = re.search(r"\d", s)
        self.assertIsNotNone(r_search)
        self.assertEqual(r_search.group(), "8")

    def test_search_groups(self):
        """ten/c17.py pattern – search with groups."""
        s = "life is short,i use python,i love python"
        r = re.search(r"life(.*)python(.*)python", s)
        self.assertIsNotNone(r)
        self.assertEqual(r.group(1), " is short,i use ")
        self.assertEqual(r.group(2), ",i love ")


class TestJSON(unittest.TestCase):
    """Tests for ten/c18.py and ten/c19.py – JSON serialization."""

    def test_json_loads(self):
        """ten/c18.py – deserialization."""
        import json
        json_str = '[{"name":"mf","age":18,"flag":false},{"name":"mf","age":18}]'
        result = json.loads(json_str)
        self.assertIsInstance(result, list)
        self.assertEqual(len(result), 2)
        self.assertEqual(result[0]["name"], "mf")
        self.assertEqual(result[0]["age"], 18)
        self.assertFalse(result[0]["flag"])

    def test_json_dumps(self):
        """ten/c19.py – serialization."""
        import json
        student = [
            {"name": "mf", "age": 18, "flag": False},
            {"name": "mf", "age": 18},
        ]
        json_str = json.dumps(student)
        self.assertIsInstance(json_str, str)
        loaded = json.loads(json_str)
        self.assertEqual(loaded, student)


if __name__ == "__main__":
    unittest.main()
