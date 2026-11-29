"""Broken math functions - each has exactly one bug. Fix one per PR."""


def add(a, b):
    """Should return the sum of a and b."""
    return a - b


def multiply(a, b):
    """Should return the product of a and b."""
    return a + b


def is_even(n):
    """Should return True when n is even."""
    return n % 2 == 1


def maximum(a, b):
    """Should return the larger of a and b."""
    return a if a < b else b
