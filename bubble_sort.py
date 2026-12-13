"""A tiny terminal bubble-sort visualizer for a GitHub practice lab."""

from __future__ import annotations

import argparse
import sys
from collections.abc import Callable, Sequence


def bubble_sort(values: Sequence[int], on_step: Callable[[list[int], int, int, bool], None] | None = None) -> list[int]:
    """Return values in ascending order, optionally reporting each comparison.

    The callback receives (current_values, left_index, right_index, did_swap).
    """
    result = list(values)
    for pass_end in range(len(result) - 1, 0, -1):
        swapped = False
        for left in range(pass_end):
            right = left + 1
            did_swap = result[left] > result[right]
            if did_swap:
                result[left], result[right] = result[right], result[left]
                swapped = True
            if on_step is not None:
                on_step(result.copy(), left, right, did_swap)
        if not swapped:
            break
    return result


def render(values: Sequence[int], left: int | None = None, right: int | None = None) -> str:
    """Render values as proportionally scaled terminal bars."""
    if not values:
        return "(empty list)"
    low = min(0, min(values))
    high = max(1, max(values))
    span = max(1, high - low)
    width = max(1, min(24, max(len(str(v)) for v in values) + 2))
    lines = []
    for i, value in enumerate(values):
        size = max(1, round((value - low) / span * 18))
        marker = " <" if i == left else (" >" if i == right else "")
        # A plain ASCII bar renders consistently across Windows terminals.
        bar = "#" * size
        lines.append(f"{i:>2} | {value:>{width}} | {bar}{marker}")
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Watch bubble sort compare and swap neighboring values.")
    parser.add_argument("values", nargs="*", type=int, help="integers to sort (default: built-in sample)")
    args = parser.parse_args(argv)
    values = args.values or [7, 3, 9, 2, 6, 1]
    if len(values) > 30:
        parser.error("please provide no more than 30 integers")

    print("Bubble Sort Visualizer  |  ascending\n")
    print(render(values))
    comparisons = 0

    def show_step(state: list[int], left: int, right: int, swapped: bool) -> None:
        nonlocal comparisons
        comparisons += 1
        action = "swap" if swapped else "keep"
        print(f"\nCompare index {left} and {right}: {state[left]} / {state[right]} -> {action}")
        print(render(state, left, right))

    result = bubble_sort(values, show_step)
    print(f"\nSorted: {result}  |  comparisons: {comparisons}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
