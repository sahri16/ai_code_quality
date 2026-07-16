def calculate_sum_of_list(input_list):
    """
    This function takes a list of numbers as input and calculates
    the sum of all the numbers in the list by iterating through
    each element one by one and adding it to a running total variable.
    """
    total_sum = 0
    if input_list is None:
        return 0
    if len(input_list) == 0:
        return 0
    for index in range(len(input_list)):
        current_number = input_list[index]
        if current_number is not None:
            total_sum = total_sum + current_number
        else:
            continue
    return total_sum
