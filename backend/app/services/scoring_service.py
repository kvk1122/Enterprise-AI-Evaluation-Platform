from difflib import SequenceMatcher


def similarity_score(
    expected: str,
    actual: str
):
    return round(
        SequenceMatcher(
            None,
            expected.lower().strip(),
            actual.lower().strip()
        ).ratio(),
        2
    )