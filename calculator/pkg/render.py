def render(expression, result):
    result_text = str(int(result)) if isinstance(result, float) and result.is_integer() else str(result)
    width = max(len(expression), len(result_text)) + 2

    lines = [
        "+" + "-" * width + "+",
        f"| {expression.ljust(width - 1)}|",
        "|" + "=" * width + "|",
        f"| {result_text.ljust(width - 1)}|",
        "+" + "-" * width + "+",
    ]
    return "\n".join(lines)

