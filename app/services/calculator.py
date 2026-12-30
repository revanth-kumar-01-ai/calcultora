from math import isfinite


class CalculatorService:
    """Perform calculator operations independently of the API layer."""

    def add(self, a: float, b: float) -> float:
        result = a + b
        if not isfinite(result):
            raise ValueError("The result must be a finite number")
        return result
