"""Adapted from Fuoli et al. (2026) with type hints and tag-pair validation."""


def do_tokenize(text: str) -> list[str]:
    return text.replace(">", "> ").replace("<", " <").split()


def xml_to_bin(xml: str, tag_name: str) -> tuple[list[int], list[str]]:
    """Return one binary label per word and the corresponding words."""
    start_tag = f"<{tag_name}>"
    end_tag = f"</{tag_name}>"
    open_tags = 0
    labels: list[int] = []
    words: list[str] = []

    for token in do_tokenize(xml):
        if token == start_tag:
            open_tags += 1
        elif token == end_tag:
            if open_tags == 0:
                raise ValueError(f"Unexpected {end_tag}")
            open_tags -= 1
        else:
            labels.append(int(open_tags > 0))
            words.append(token)

    if open_tags:
        raise ValueError(f"Missing {end_tag}")
    return labels, words
