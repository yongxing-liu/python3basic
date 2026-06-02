# -*- coding: utf-8 -*-
"""Tests for the twl/ module (lambda, map, filter, decorators)."""

import sys
import os
import unittest
from unittest.mock import patch
from functools import reduce

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


class TestAddFunction(unittest.TestCase):
    """Tests for twl/c1.py – add(x, y) and lambda equivalent."""

    def _import_module(self):
        sys.path.insert(0, os.path.join(ROOT, "twl"))
        try:
            with patch("builtins.print"):
                import importlib
                mod = importlib.import_module("c1")
                importlib.reload(mod)
            return mod
        finally:
            sys.path.pop(0)

    def test_add_basic(self):
        mod = self._import_module()
        self.assertEqual(mod.add(1, 2), 3)

    def test_add_negative(self):
        mod = self._import_module()
        self.assertEqual(mod.add(-1, -2), -3)

    def test_add_zero(self):
        mod = self._import_module()
        self.assertEqual(mod.add(0, 0), 0)

    def test_add_strings(self):
        mod = self._import_module()
        self.assertEqual(mod.add("hello", " world"), "hello world")


class TestSquareMap(unittest.TestCase):
    """Tests for twl/c2.py – square(x, y) with map."""

    def _import_module(self):
        sys.path.insert(0, os.path.join(ROOT, "twl"))
        try:
            with patch("builtins.print"):
                import importlib
                mod = importlib.import_module("c2")
                importlib.reload(mod)
            return mod
        finally:
            sys.path.pop(0)

    def test_square_basic(self):
        mod = self._import_module()
        self.assertEqual(mod.square(3, 4), 12)

    def test_square_zero(self):
        mod = self._import_module()
        self.assertEqual(mod.square(0, 5), 0)

    def test_square_with_map(self):
        mod = self._import_module()
        list_x = [1, 2, 3]
        list_y = [1, 4, 9]
        result = list(map(mod.square, list_x, list_y))
        self.assertEqual(result, [1, 8, 27])


class TestLambdaPatterns(unittest.TestCase):
    """Tests for lambda patterns from twl/c1.py and twl/c3.py."""

    def test_lambda_add(self):
        f = lambda x, y: x + y
        self.assertEqual(f(1, 2), 3)

    def test_lambda_square_map(self):
        """twl/c3.py pattern – lambda with map."""
        list_x = [1, 2, 3, 4, 5, 6, 7, 8]
        r = list(map(lambda x: x * x, list_x))
        self.assertEqual(r, [1, 4, 9, 16, 25, 36, 49, 64])

    def test_lambda_two_lists_map(self):
        """twl/c3.py pattern – lambda with two lists."""
        list_x = [1, 2, 3, 4, 5, 6, 7, 8]
        list_y = [1, 4, 9, 16, 25, 36, 49, 64]
        r = list(map(lambda x, y: x * x + y, list_x, list_y))
        self.assertEqual(r, [2, 8, 18, 32, 50, 72, 98, 128])

    def test_ternary_expression(self):
        """twl/c1.py – ternary expression."""
        x, y = 2, 1
        r = x if x > y else y
        self.assertEqual(r, 2)

    def test_ternary_expression_equal(self):
        x, y = 5, 5
        r = x if x > y else y
        self.assertEqual(r, 5)


class TestReduce(unittest.TestCase):
    """Tests for twl/c4.py – reduce patterns."""

    def test_reduce_string_concat(self):
        list_x = ["1", "2", "3", "4", "5", "6", "7", "8"]
        r = reduce(lambda x, y: x + y, list_x, "aaa")
        self.assertEqual(r, "aaa12345678")

    def test_reduce_sum(self):
        r = reduce(lambda x, y: x + y, [1, 2, 3, 4, 5])
        self.assertEqual(r, 15)

    def test_reduce_with_initial(self):
        r = reduce(lambda x, y: x + y, [1, 2, 3], 10)
        self.assertEqual(r, 16)


class TestFilter(unittest.TestCase):
    """Tests for twl/c5.py – filter patterns."""

    def test_filter_truthy(self):
        list_x = [1, 0, 1, 0, 0, 1]
        r = list(filter(lambda x: x, list_x))
        self.assertEqual(r, [1, 1, 1])

    def test_filter_empty(self):
        r = list(filter(lambda x: x > 10, [1, 2, 3]))
        self.assertEqual(r, [])

    def test_filter_all_pass(self):
        r = list(filter(lambda x: x > 0, [1, 2, 3]))
        self.assertEqual(r, [1, 2, 3])


class TestDecorator(unittest.TestCase):
    """Tests for twl/c8.py and twl/c9.py – decorator patterns."""

    def test_basic_decorator(self):
        """twl/c8.py – basic decorator wraps function."""
        call_log = []

        def decorator(func):
            def wrapper():
                call_log.append("before")
                func()
                call_log.append("after")
            return wrapper

        @decorator
        def f1():
            call_log.append("f1")

        f1()
        self.assertEqual(call_log, ["before", "f1", "after"])

    def test_decorator_with_args(self):
        """twl/c9.py – decorator with *args, **kw."""
        call_log = []

        def decorator(func):
            def wrapper(*args, **kw):
                call_log.append("before")
                func(*args, **kw)
            return wrapper

        @decorator
        def f1(name):
            call_log.append(name)

        @decorator
        def f2(a, b):
            call_log.append(f"{a},{b}")

        f1("test")
        self.assertEqual(call_log, ["before", "test"])

        call_log.clear()
        f2("a", "b")
        self.assertEqual(call_log, ["before", "a,b"])

    def test_decorator_with_kwargs(self):
        """twl/c9.py – decorator with keyword arguments."""
        captured = {}

        def decorator(func):
            def wrapper(*args, **kw):
                func(*args, **kw)
            return wrapper

        @decorator
        def f3(a, b, **kw):
            captured.update(kw)

        f3("x", "y", key1=1, key2=2)
        self.assertEqual(captured, {"key1": 1, "key2": 2})


if __name__ == "__main__":
    unittest.main()
