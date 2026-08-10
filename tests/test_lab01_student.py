"""Student-authored unit tests for Lab 01 public functions."""

from __future__ import annotations

import pytest

from src.lab01 import classify_score, format_student_record


def test_classify_score_typical_valid_case() -> None:
    """Test a typical valid score in the amber range."""
    assert classify_score(70) == "amber"


def test_classify_score_boundary_59_60() -> None:
    """Test lower boundary around 59/60 (red to amber transition)."""
    assert classify_score(59) == "red"
    assert classify_score(60) == "amber"


def test_classify_score_boundary_79_80() -> None:
    """Test upper boundary around 79/80 (amber to green transition)."""
    assert classify_score(79) == "amber"
    assert classify_score(80) == "green"


def test_classify_score_invalid_type_raises_type_error() -> None:
    """Test that boolean or non-integer inputs raise TypeError."""
    with pytest.raises(TypeError):
        classify_score(True)  # type: ignore[arg-type]


def test_format_student_record_valid() -> None:
    """Test valid record formatting with whitespace trimming."""
    assert format_student_record("  Grace Hopper  ", 95) == "Grace Hopper | 95 | green"
