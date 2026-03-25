class Calculator:
    def __init__(self):
        self.precedence = {
            "+": 1,
            "-": 1,
            "*": 2,
            "/": 2,
        }

    def evaluate(self, expression):
        tokens = expression.split()
        if not tokens:
            return None

        values = []
        operators = []

        for token in tokens:
            if self._is_number(token):
                values.append(float(token))
                continue

            if token not in self.precedence:
                raise ValueError(f"Invalid operator: {token}")

            while operators and self.precedence[operators[-1]] >= self.precedence[token]:
                self._apply_operator(values, operators.pop())
            operators.append(token)

        while operators:
            self._apply_operator(values, operators.pop())

        if len(values) != 1:
            raise ValueError("Invalid expression")

        result = values[0]
        if result.is_integer():
            return int(result)
        return result

    def _apply_operator(self, values, operator):
        if len(values) < 2:
            raise ValueError("Not enough operands")
        right = values.pop()
        left = values.pop()

        if operator == "+":
            values.append(left + right)
        elif operator == "-":
            values.append(left - right)
        elif operator == "*":
            values.append(left * right)
        elif operator == "/":
            values.append(left / right)

    def _is_number(self, token):
        try:
            float(token)
            return True
        except ValueError:
            return False
