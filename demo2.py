def calculate_mean(numbers):
    """Calculate the mean (average) of a list of numbers."""
    if not numbers:
        return 0
    return sum(numbers) / len(numbers)


def calculate_median(numbers):
    """Calculate the median (middle value) of a list of numbers."""
    if not numbers:
        return 0
    sorted_numbers = sorted(numbers)
    n = len(sorted_numbers)
    if n % 2 == 1:
        return sorted_numbers[n // 2]
    else:
        return (sorted_numbers[n // 2 - 1] + sorted_numbers[n // 2]) / 2


def calculate_mode(numbers):
    """Calculate the mode (most frequent value) of a list of numbers."""
    if not numbers:
        return None
    counts = {}
    for number in numbers:
        counts[number] = counts.get(number, 0) + 1

    max_count = max(counts.values())
    modes = [number for number, count in counts.items() if count == max_count]
    return modes[0] if len(modes) == 1 else modes
