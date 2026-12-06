"""Tests for the io.prettyPrint and io.uglyPrint native functions."""
import io
import random
import unittest
from contextlib import redirect_stdout

import native_functions as nf


def capture(fn, *args):
    """Call fn(*args) and return everything it printed."""
    buf = io.StringIO()
    with redirect_stdout(buf):
        fn(*args)
    return buf.getvalue()


class PrettyPrintTests(unittest.TestCase):
    def test_two_expressions_one_per_line_with_blank_line(self):
        out = capture(nf.pretty_print, "hello", 42)
        self.assertEqual(out, "hello\n42\n\n")

    def test_strings_are_not_quoted(self):
        out = capture(nf.pretty_print, "a", "b")
        self.assertEqual(out, "a\nb\n\n")

    def test_list_uses_vertex_repr(self):
        out = capture(nf.pretty_print, [1, 2], "done")
        self.assertEqual(out, "[1, 2]\ndone\n\n")

    def test_dict_uses_vertex_repr(self):
        out = capture(nf.pretty_print, {"x": 1}, True)
        self.assertEqual(out, '{"x": 1}\ntrue\n\n')

    def test_numbers_and_booleans(self):
        out = capture(nf.pretty_print, 3.5, False)
        self.assertEqual(out, "3.5\nfalse\n\n")

    def test_nested_list(self):
        out = capture(nf.pretty_print, [1, [2, "three"]], None)
        self.assertEqual(out, '[1, [2, "three"]]\nnull\n\n')


class UglyPrintTests(unittest.TestCase):
    def setUp(self):
        random.seed(0)  # makes the split point repeatable

    def test_no_spaces_remain(self):
        out = capture(nf.ugly_print, "hello world", "bye now")
        self.assertNotIn(" ", out)
        self.assertNotIn("\t", out)

    def test_two_lines_printed(self):
        out = capture(nf.ugly_print, "abc", "def")
        self.assertEqual(len(out.splitlines()), 2)

    def test_text_is_preserved_in_order(self):
        out = capture(nf.ugly_print, "abc", "def")
        self.assertEqual(out.replace("\n", ""), "abcdef")

    def test_split_point_is_random(self):
        random.seed(1)
        first = capture(nf.ugly_print, "abcdefghij", "klmnopqrst")
        random.seed(2)
        second = capture(nf.ugly_print, "abcdefghij", "klmnopqrst")
        self.assertNotEqual(first, second)

    def test_empty_input_prints_one_blank_line(self):
        out = capture(nf.ugly_print, "", "")
        self.assertEqual(out, "\n")

    def test_whole_string_can_land_on_one_line(self):
        random.seed(0)
        out = capture(nf.ugly_print, "ab", "")
        self.assertEqual(out.replace("\n", ""), "ab")


class RegistryTests(unittest.TestCase):
    def test_both_names_are_registered(self):
        self.assertIn("io.prettyPrint", nf.NATIVE_FUNCTIONS)
        self.assertIn("io.uglyPrint", nf.NATIVE_FUNCTIONS)

    def test_registry_points_at_the_right_functions(self):
        self.assertIs(nf.NATIVE_FUNCTIONS["io.prettyPrint"], nf.pretty_print)
        self.assertIs(nf.NATIVE_FUNCTIONS["io.uglyPrint"], nf.ugly_print)


if __name__ == "__main__":
    unittest.main()
