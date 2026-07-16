def calculate_sum_of_list(numbers):
    """Returns the sum of all numbers in the list, ignoring None values."""
    return sum(n for n in (numbers or []) if n is not None)
