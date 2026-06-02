# -*- coding: utf-8 -*-
"""Tests for the nine/ module (OOP chapter)."""

import sys
import os
import unittest
from unittest.mock import patch

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


class TestHuman(unittest.TestCase):
    """Tests for nine/c6.py – Human class."""

    def _import_module(self):
        sys.path.insert(0, os.path.join(ROOT, "nine"))
        try:
            import importlib
            mod = importlib.import_module("c6")
            importlib.reload(mod)
            return mod
        finally:
            sys.path.pop(0)

    def test_human_init(self):
        mod = self._import_module()
        h = mod.Human("Alice", 30)
        self.assertEqual(h.name, "Alice")
        self.assertEqual(h.age, 30)

    def test_human_class_variable_sum(self):
        mod = self._import_module()
        self.assertEqual(mod.Human.sum, 0)

    def test_human_get_name(self):
        mod = self._import_module()
        h = mod.Human("Bob", 25)
        with patch("builtins.print") as mock_print:
            h.get_name()
            mock_print.assert_called_once_with("Bob")

    def test_human_multiple_instances(self):
        mod = self._import_module()
        h1 = mod.Human("Alice", 30)
        h2 = mod.Human("Bob", 25)
        self.assertNotEqual(id(h1), id(h2))
        self.assertEqual(h1.name, "Alice")
        self.assertEqual(h2.name, "Bob")


class TestStudent(unittest.TestCase):
    """Tests for nine/c1.py – Student class."""

    def _import_module(self):
        sys.path.insert(0, os.path.join(ROOT, "nine"))
        try:
            with patch("builtins.print"):
                import importlib
                mod = importlib.import_module("c1")
                importlib.reload(mod)
            return mod
        finally:
            sys.path.pop(0)

    def test_student_init(self):
        mod = self._import_module()
        with patch("builtins.print"):
            s = mod.Student("Charlie", 20)
        self.assertEqual(s.name, "Charlie")
        self.assertEqual(s.age, 20)

    def test_student_class_variables(self):
        mod = self._import_module()
        self.assertEqual(mod.Student.sum, 0)
        self.assertEqual(mod.Student.name, "mf")
        self.assertEqual(mod.Student.age, 0)

    def test_student_do_homework(self):
        mod = self._import_module()
        with patch("builtins.print") as mock_print:
            s = mod.Student("Test", 18)
            mock_print.reset_mock()
            s.do_homework()
            mock_print.assert_called_once_with("homework")

    def test_student_plus_sum(self):
        mod = self._import_module()
        mod.Student.sum = 0
        with patch("builtins.print") as mock_print:
            mod.Student.plus_sum()
        self.assertEqual(mod.Student.sum, 1)

    def test_student_instance_overrides_class_var(self):
        mod = self._import_module()
        with patch("builtins.print"):
            s = mod.Student("Override", 99)
        self.assertEqual(s.name, "Override")
        self.assertEqual(mod.Student.name, "mf")


if __name__ == "__main__":
    unittest.main()
