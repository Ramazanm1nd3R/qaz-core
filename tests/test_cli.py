"""Tests for the qaz command-line interface."""

import pytest

from qaz_core.cli import main


def test_auto_detects_cyrillic_to_latin(capsys: pytest.CaptureFixture[str]) -> None:
    assert main(["Сәлем, әлем!"]) == 0
    assert capsys.readouterr().out.strip() == "Sälem, älem!"


def test_auto_detects_latin_to_cyrillic(capsys: pytest.CaptureFixture[str]) -> None:
    assert main(["Sälem, älem!"]) == 0
    assert capsys.readouterr().out.strip() == "Сәлем, әлем!"


def test_explicit_scheme(capsys: pytest.CaptureFixture[str]) -> None:
    assert main(["--scheme", "ascii", "Шымкент"]) == 0
    assert capsys.readouterr().out.strip() == "Shymkent"


def test_reverse_on_one_way_scheme_errors(capsys: pytest.CaptureFixture[str]) -> None:
    code = main(["--to", "cyrillic", "--scheme", "ascii", "salem"])
    assert code == 1
    assert "one-way" in capsys.readouterr().err
