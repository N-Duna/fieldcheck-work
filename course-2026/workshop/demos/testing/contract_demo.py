"""Optional contract example: the stated postcondition is deliberately false."""


def remaining(capacity: int, used: int):
    """Report remaining slots.

    pre: capacity >= 0
    pre: 0 <= used <= capacity
    post: __return__ > 0
    """
    return capacity - used


def divide(a, b):
    """Reject a zero divisor even when Python runs with optimization enabled."""
    if b == 0:
        raise ValueError("b must be nonzero")
    return a / b


def unsafe_slots(n):
    """Deliberately unsafe external-input validation; compare with require_slots."""
    assert n >= 1
    return n


def require_slots(n):
    """Require at least one slot, including when Python runs with optimization."""
    if n < 1:
        raise ValueError("Need at least one slot")
    return n
