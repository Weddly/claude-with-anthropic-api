def greeting():
    print("Hello!")


def calculate_pi_to_5_digits():
    """
    Calculate pi to the 5th digit using the Machin formula.
    Returns pi rounded to 5 decimal places: 3.14159
    """
    from decimal import Decimal, getcontext
    
    # Set precision high enough to calculate accurately
    getcontext().prec = 50
    
    # Using Machin's formula: pi/4 = 4*arctan(1/5) - arctan(1/239)
    # This converges quickly and is suitable for calculating pi
    
    def arctan(x, num_terms=100):
        """Calculate arctan using Taylor series"""
        getcontext().prec = 50
        x = Decimal(x)
        power = x
        result = power
        for n in range(1, num_terms):
            power *= -x * x
            result += power / (2 * n + 1)
        return result
    
    one = Decimal(1)
    pi = 4 * (4 * arctan(one / 5) - arctan(one / 239))
    
    # Round to 5 decimal places
    pi_5_digits = round(float(pi), 5)
    
    return pi_5_digits