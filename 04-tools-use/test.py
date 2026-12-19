import sys
from main import calculate_pi_to_5_digits


def test_pi_calculation():
    """Test the calculate_pi_to_5_digits function"""
    
    print("Testing calculate_pi_to_5_digits()...")
    print("-" * 50)
    
    # Calculate pi to 5 digits
    pi_result = calculate_pi_to_5_digits()
    
    # Expected value of pi to 5 decimal places
    expected_pi = 3.14159
    
    print(f"Calculated pi (5 digits): {pi_result}")
    print(f"Expected pi (5 digits):   {expected_pi}")
    print("-" * 50)
    
    # Check if the result is correct
    if pi_result == expected_pi:
        print("✓ TEST PASSED: Pi calculated correctly to 5 decimal places!")
        return True
    else:
        print(f"✗ TEST FAILED: Expected {expected_pi}, but got {pi_result}")
        return False


def test_pi_range():
    """Test that pi is within the expected range"""
    
    print("\nTesting pi is within expected range...")
    print("-" * 50)
    
    pi_result = calculate_pi_to_5_digits()
    
    # Pi should be between 3.14158 and 3.14160
    lower_bound = 3.14158
    upper_bound = 3.14160
    
    print(f"Calculated pi: {pi_result}")
    print(f"Lower bound:   {lower_bound}")
    print(f"Upper bound:   {upper_bound}")
    print("-" * 50)
    
    if lower_bound <= pi_result <= upper_bound:
        print("✓ TEST PASSED: Pi is within the expected range!")
        return True
    else:
        print(f"✗ TEST FAILED: Pi {pi_result} is outside range [{lower_bound}, {upper_bound}]")
        return False


if __name__ == "__main__":
    print("=" * 50)
    print("TESTING PI CALCULATION FUNCTION")
    print("=" * 50)
    
    # Run tests
    test1_passed = test_pi_calculation()
    test2_passed = test_pi_range()
    
    print("\n" + "=" * 50)
    if test1_passed and test2_passed:
        print("ALL TESTS PASSED! ✓")
        sys.exit(0)
    else:
        print("SOME TESTS FAILED! ✗")
        sys.exit(1)
