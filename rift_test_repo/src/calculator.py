from src.base import BaseLogic # This will fail because base.py has an Import Error

class Calculator(BaseLogic):
    def add(self, a, b):
        return a + b