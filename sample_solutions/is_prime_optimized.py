def check_if_number_is_prime(n):
    """Returns True if n is a prime number, checking divisors only up to sqrt(n)."""
    if n is None or n < 2:
        return False
    return all(n % divisor != 0 for divisor in range(2, int(n ** 0.5) + 1))
