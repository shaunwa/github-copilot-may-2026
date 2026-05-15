def calculate_stats(numbers):
    """
    Calculate the mean, median, and mode for a list of numbers.
    
    Args:
        numbers: A list of numbers
        
    Returns:
        A dictionary with keys 'mean', 'median', and 'mode'
    """
    if not numbers:
        return {'mean': None, 'median': None, 'mode': None}
    
    # Calculate mean
    mean = sum(numbers) / len(numbers)
    
    # Calculate median
    sorted_numbers = sorted(numbers)
    n = len(sorted_numbers)
    if n % 2 == 1:
        median = sorted_numbers[n // 2]
    else:
        median = (sorted_numbers[n // 2 - 1] + sorted_numbers[n // 2]) / 2
    
    # Calculate mode
    frequency = {}
    for num in numbers:
        frequency[num] = frequency.get(num, 0) + 1
    
    max_frequency = max(frequency.values())
    modes = [num for num, freq in frequency.items() if freq == max_frequency]
    mode = modes[0] if len(modes) == 1 else modes
    
    return {'mean': mean, 'median': median, 'mode': mode}
