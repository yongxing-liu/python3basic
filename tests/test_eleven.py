# -*- coding: utf-8 -*-
"""Tests for the eleven/ module (enums, closures)."""

import sys
import os
import unittest
from unittest.mock import patch
from enum import Enum, IntEnum

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


class TestVIPEnum(unittest.TestCase):
    """Tests for eleven/c4.py – VIP Enum."""

    def _import_module(self):
        sys.path.insert(0, os.path.join(ROOT, "eleven"))
        try:
            with patch("builtins.print"):
                import importlib
                mod = importlib.import_module("c4")
                importlib.reload(mod)
            return mod
        finally:
            sys.path.pop(0)

    def test_enum_values(self):
        mod = self._import_module()
        self.assertEqual(mod.VIP.YELLOW.value, 1)
        self.assertEqual(mod.VIP.GREEN.value, 2)
        self.assertEqual(mod.VIP.BLACK.value, 3)
        self.assertEqual(mod.VIP.RED.value, 4)

    def test_enum_names(self):
        mod = self._import_module()
        self.assertEqual(mod.VIP.YELLOW.name, "YELLOW")
        self.assertEqual(mod.VIP.GREEN.name, "GREEN")

    def test_enum_access_by_value(self):
        mod = self._import_module()
        self.assertEqual(mod.VIP(1), mod.VIP.YELLOW)
        self.assertEqual(mod.VIP(3), mod.VIP.BLACK)

    def test_enum_access_by_name(self):
        mod = self._import_module()
        self.assertEqual(mod.VIP["GREEN"], mod.VIP.GREEN)

    def test_enum_iteration(self):
        mod = self._import_module()
        members = list(mod.VIP)
        self.assertEqual(len(members), 4)

    def test_enum_identity(self):
        mod = self._import_module()
        self.assertIs(mod.VIP.GREEN, mod.VIP.GREEN)

    def test_enum_is_immutable(self):
        mod = self._import_module()
        with self.assertRaises(AttributeError):
            mod.VIP.YELLOW = 6


class TestVIPEnumAlias(unittest.TestCase):
    """Tests for eleven/c2.py – VIP Enum with alias."""

    def _import_module(self):
        sys.path.insert(0, os.path.join(ROOT, "eleven"))
        try:
            with patch("builtins.print"):
                import importlib
                mod = importlib.import_module("c2")
                importlib.reload(mod)
            return mod
        finally:
            sys.path.pop(0)

    def test_alias_resolves_to_original(self):
        mod = self._import_module()
        self.assertIs(mod.VIP.YELLOW_ALIAS, mod.VIP.YELLOW)

    def test_alias_same_value(self):
        mod = self._import_module()
        self.assertEqual(mod.VIP.YELLOW_ALIAS.value, mod.VIP.YELLOW.value)

    def test_members_include_aliases(self):
        mod = self._import_module()
        self.assertIn("YELLOW_ALIAS", mod.VIP.__members__)


class TestClosure(unittest.TestCase):
    """Tests for eleven/c9.py – curve_pre() closure."""

    def _import_module(self):
        sys.path.insert(0, os.path.join(ROOT, "eleven"))
        try:
            with patch("builtins.print"):
                import importlib
                mod = importlib.import_module("c9")
                importlib.reload(mod)
            return mod
        finally:
            sys.path.pop(0)

    def test_closure_basic(self):
        mod = self._import_module()
        f = mod.curve_pre()
        self.assertEqual(f(2), 100)  # 25 * 2 * 2

    def test_closure_zero(self):
        mod = self._import_module()
        f = mod.curve_pre()
        self.assertEqual(f(0), 0)

    def test_closure_negative(self):
        mod = self._import_module()
        f = mod.curve_pre()
        self.assertEqual(f(-1), 25)  # 25 * (-1) * (-1)

    def test_closure_captures_environment(self):
        mod = self._import_module()
        f = mod.curve_pre()
        self.assertIsNotNone(f.__closure__)
        self.assertEqual(f.__closure__[0].cell_contents, 25)


class TestGo(unittest.TestCase):
    """Tests for eleven/c16.py – go(step) using global state."""

    def _import_module(self):
        sys.path.insert(0, os.path.join(ROOT, "eleven"))
        try:
            with patch("builtins.print"):
                import importlib
                mod = importlib.import_module("c16")
                importlib.reload(mod)
            return mod
        finally:
            sys.path.pop(0)

    def test_go_sequential(self):
        mod = self._import_module()
        mod.origin = 0
        self.assertEqual(mod.go(2), 2)
        self.assertEqual(mod.go(3), 5)
        self.assertEqual(mod.go(6), 11)

    def test_go_negative(self):
        mod = self._import_module()
        mod.origin = 0
        self.assertEqual(mod.go(-5), -5)

    def test_go_updates_origin(self):
        mod = self._import_module()
        mod.origin = 0
        mod.go(10)
        self.assertEqual(mod.origin, 10)


class TestClosureF1(unittest.TestCase):
    """Tests for eleven/c14.py – f1() closure returning f2."""

    def _import_module(self):
        sys.path.insert(0, os.path.join(ROOT, "eleven"))
        try:
            with patch("builtins.print"):
                import importlib
                mod = importlib.import_module("c14")
                importlib.reload(mod)
            return mod
        finally:
            sys.path.pop(0)

    def test_closure_returns_function(self):
        mod = self._import_module()
        f = mod.f1()
        self.assertTrue(callable(f))

    def test_closure_returns_captured_value(self):
        mod = self._import_module()
        f = mod.f1()
        self.assertEqual(f(), 10)

    def test_closure_has_closure_cells(self):
        mod = self._import_module()
        f = mod.f1()
        self.assertIsNotNone(f.__closure__)


if __name__ == "__main__":
    unittest.main()
