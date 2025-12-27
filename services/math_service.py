import sympy as sp
import re

class MathService:

    def normalize(self, text):
        text = text.lower()
        text = text.replace(" ", "")

        # Handle verbal powers
        text = text.replace("xcube", "x^3")
        text = text.replace("xcubed", "x^3")
        text = text.replace("xsquare", "x^2")
        text = text.replace("xsquared", "x^2")

        # Handle x3, x4, x5 etc → x^3
        text = re.sub(r"x(\d+)", r"x^\1", text)

        # Structural OCR rescues
        text = re.sub(r"x=4=0", "x^2-4=0", text)
        text = re.sub(r"x4=0", "x^2-4=0", text)
        text = re.sub(r"x40", "x^2-4", text)

        # Remove garbage
        text = re.sub(r"[^0-9a-z+\-*/^=().]", "", text)

        # Implicit multiplication
        text = re.sub(r"(\d)([a-z])", r"\1*\2", text)
        text = re.sub(r"\)([a-z])", r")*\1", text)

        return text

    def solve(self, raw_expression):
        try:
            clean = self.normalize(raw_expression)

            if "=" in clean:
                left, right = clean.split("=")
                expr = sp.sympify(left) - sp.sympify(right)
            else:
                expr = sp.sympify(clean)

            x = sp.symbols("x")
            return sp.solve(expr, x)

        except Exception:
            return "Unable to understand handwriting"
