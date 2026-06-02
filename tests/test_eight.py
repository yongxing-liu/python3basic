# -*- coding: utf-8 -*-
"""Tests for the eight/ module (functions chapter)."""

import sys
import os
import unittest
from unittest.mock import patch
from io import StringIO

# Add the repo root so we can import submodules
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


class TestAdd(unittest.TestCase):
    """Tests for eight/c2.py – add(x, y)."""

    def _import_module(self):
        sys.path.insert(0, os.path.join(ROOT, "eight"))
        try:
            with patch("builtins.print"):
                import importlib
                mod = importlib.import_module("c2")
                importlib.reload(mod)  # ensure fresh import
            return mod
        finally:
            sys.path.pop(0)

    def test_add_positive_integers(self):
        mod = self._import_module()
        self.assertEqual(mod.add(1, 2), 3)

    def test_add_negative_numbers(self):
        mod = self._import_module()
        self.assertEqual(mod.add(-1, -2), -3)

    def test_add_zero(self):
        mod = self._import_module()
        self.assertEqual(mod.add(0, 0), 0)

    def test_add_floats(self):
        mod = self._import_module()
        self.assertAlmostEqual(mod.add(1.5, 2.5), 4.0)

    def test_add_mixed_sign(self):
        mod = self._import_module()
        self.assertEqual(mod.add(-3, 5), 2)


class TestDamage(unittest.TestCase):
    """Tests for eight/c3.py – damage(skill1, skill2)."""

    def _import_module(self):
        sys.path.insert(0, os.path.join(ROOT, "eight"))
        try:
            with patch("builtins.print"):
                import importlib
                mod = importlib.import_module("c3")
                importlib.reload(mod)
            return mod
        finally:
            sys.path.pop(0)

    def test_damage_basic(self):
        mod = self._import_module()
        d1, d2 = mod.damage(3, 6)
        self.assertEqual(d1, 9)   # 3 * 3
        self.assertEqual(d2, 22)  # 6 * 2 + 10

    def test_damage_zero(self):
        mod = self._import_module()
        d1, d2 = mod.damage(0, 0)
        self.assertEqual(d1, 0)
        self.assertEqual(d2, 10)

    def test_damage_large_values(self):
        mod = self._import_module()
        d1, d2 = mod.damage(100, 200)
        self.assertEqual(d1, 300)
        self.assertEqual(d2, 410)

    def test_damage_returns_tuple(self):
        mod = self._import_module()
        result = mod.damage(1, 1)
        self.assertIsInstance(result, tuple)
        self.assertEqual(len(result), 2)


class TestSqusum(unittest.TestCase):
    """Tests for eight/c8.py – squsum(*param) and city_temp(**param)."""

    def _import_module(self):
        sys.path.insert(0, os.path.join(ROOT, "eight"))
        try:
            with patch("builtins.print"):
                import importlib
                mod = importlib.import_module("c8")
                importlib.reload(mod)
            return mod
        finally:
            sys.path.pop(0)

    def test_squsum_basic(self):
        mod = self._import_module()
        with patch("builtins.print") as mock_print:
            mod.squsum(1, 2, 3, 4)
            mock_print.assert_called_with(30)  # 1+4+9+16

    def test_squsum_single(self):
        mod = self._import_module()
        with patch("builtins.print") as mock_print:
            mod.squsum(5)
            mock_print.assert_called_with(25)

    def test_squsum_empty(self):
        mod = self._import_module()
        with patch("builtins.print") as mock_print:
            mod.squsum()
            mock_print.assert_called_with(0)

    def test_city_temp(self):
        mod = self._import_module()
        with patch("builtins.print") as mock_print:
            mod.city_temp(bj="32c", sh="31c")
            calls = mock_print.call_args_list
            self.assertEqual(len(calls), 2)


class TestScope(unittest.TestCase):
    """Tests for eight/c9.py – variable scoping."""

    def _import_module(self):
        sys.path.insert(0, os.path.join(ROOT, "eight"))
        try:
            with patch("builtins.print"):
                import importlib
                mod = importlib.import_module("c9")
                importlib.reload(mod)
            return mod
        finally:
            sys.path.pop(0)

    def test_global_c_unchanged_after_add(self):
        mod = self._import_module()
        with patch("builtins.print"):
            mod.add(1, 2)
        self.assertEqual(mod.c, 50)

    def test_add_prints_local_sum(self):
        mod = self._import_module()
        with patch("builtins.print") as mock_print:
            mod.add(10, 20)
            mock_print.assert_called_with(30)


if __name__ == "__main__":
    unittest.main()
