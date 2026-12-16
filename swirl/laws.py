"""Moments and independent sums of finite probability laws."""

from collections import Counter


def variance(law):
    mean = sum(value * mass for value, mass in law.items())
    return sum((value - mean)**2 * mass for value, mass in law.items())


def convolve(left, right):
    result = Counter()
    for a, p in left.items():
        for b, q in right.items():
            result[a + b] += p * q
    return result
