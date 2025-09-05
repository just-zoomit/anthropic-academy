def greeting():
    print("Hello There")

def calculate_pi(precision=5):
    """
    Calculate the value of Pi to the specified precision using the Nilakantha series.
    
    Args:
        precision: The number of decimal digits of precision required
    
    Returns:
        float: The calculated value of Pi to the specified precision
    """
    # Starting with 3 as the first term
    pi = 3.0
    
    # The number of iterations needed for 5 decimal places
    # This is an estimate, we'll check the precision inside the loop
    iterations = 1000
    
    # We'll start with the second term which is positive
    sign = 1
    denominator = 2
    
    for i in range(iterations):
        # Calculate the next term in the series
        term = sign * (4 / (denominator * (denominator + 1) * (denominator + 2)))
        pi += term
        
        # Check if we've reached the desired precision
        if abs(term) < 10 ** (-precision - 1):
            break
        
        # Update for the next term
        sign *= -1
        denominator += 2
    
    # Round to the specified precision
    return round(pi, precision)

# Example usage
if __name__ == "__main__":
    pi_value = calculate_pi()
    print(f"Pi to the 5th digit: {pi_value}")