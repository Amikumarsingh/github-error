import pytest
from src.calculator import Calculator
from src.models import process_score

def test_calc():
    c = Calculator()
    assert c.add(1, 1) == 2

def test_types():
    assert process_score(10) == 20