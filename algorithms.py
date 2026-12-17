from __future__ import annotations


def sum_divisible_in_range(low: int, high: int, k: int) -> int:
    if low > high:
        return 0
    first = ((low + k - 1) // k) * k
    last = (high // k) * k
    if first > last:
        return 0
    count = (last - first) // k + 1
    return count * (first + last) // 2


def find_balance_point(weights: list[int]) -> int:
    total = sum(weights)
    left = 0
    for i in range(len(weights)):
        right = total - left - weights[i]
        if left == right:
            return i
        left = left + weights[i]
    return -1


def has_schedule_conflict(slots: list[tuple[int, int]]) -> bool:
    slots = sorted(slots)
    for i in range(1, len(slots)):
        previous_end = slots[i - 1][1]
        current_start = slots[i][0]
        if current_start < previous_end:
            return True
    return False
