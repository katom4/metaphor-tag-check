import pytest

from metaphor_tags import xml_to_bin


@pytest.mark.parametrize(
    ("text", "labels"),
    [
        ("Prices climbed yesterday", [0, 0, 0]),
        ("Prices <Metaphor>climbed</Metaphor> yesterday", [0, 1, 0]),
    ],
)
def test_labels_and_words(text: str, labels: list[int]) -> None:
    assert xml_to_bin(text, "Metaphor") == (labels, ["Prices", "climbed", "yesterday"])


@pytest.mark.parametrize(
    ("text", "message"),
    [
        ("Prices <Metaphor>climbed yesterday", "Missing </Metaphor>"),
        ("Prices climbed</Metaphor> yesterday", "Unexpected </Metaphor>"),
    ],
)
def test_unmatched_tag(text: str, message: str) -> None:
    with pytest.raises(ValueError, match=message):
        xml_to_bin(text, "Metaphor")
