"""The small calculation shared by the Chapter 5 teaching demonstrations."""


def mean_seconds(seconds):
    """Return the mean job duration in seconds; reject an empty list."""
    if not seconds:
        raise ValueError("No job times")
    return sum(seconds) / len(seconds)
