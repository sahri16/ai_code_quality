def check_if_number_is_prime(number_to_check):
    """
    This function checks whether a given number is a prime number
    or not by trying to divide it by every integer from 2 up to
    the number itself minus one, and if any of those divisions
    result in a remainder of zero, the number is not prime.
    """
    if number_to_check is None:
        return False
    if number_to_check < 2:
        return False
    if number_to_check == 2:
        return True
    is_prime_flag = True
    for divisor in range(2, number_to_check):
        if number_to_check % divisor == 0:
            is_prime_flag = False
            break
        else:
            continue
    if is_prime_flag == True:
        return True
    else:
        return False
