def evaluate_answer(
    expected_answer: str,
    actual_answer: str
):
    expected = expected_answer.lower().strip()
    actual = actual_answer.lower().strip()

    if expected == actual:
        return 1

    return 0