def factorial(n):
    """Calculate the factorial of n (n!)."""
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers")
    if n == 0 or n == 1:
        return 1
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result

def fibonacci(n):
    """Return the nth Fibonacci number."""
    if n < 0:
        raise ValueError("Fibonacci is not defined for negative numbers")
    if n == 0:
        return 0
    if n == 1:
        return 1
    a, b = 0, 1
    for _ in range(2, n + 1):
        a, b = b, a + b
    return b

def is_prime(n):
    """Check if n is a prime number."""
    if n <= 1:
        return False
    if n <= 3:
        return True
    if n % 2 == 0 or n % 3 == 0:
        return False
    i = 5
    while i * i <= n:
        if n % i == 0 or n % (i + 2) == 0:
            return False
        i += 6
    return True

def gcd(a, b):
    """Calculate the greatest common divisor of a and b."""
    while b:
        a, b = b, a % b
    return a

def lcm(a, b):
    """Calculate the least common multiple of a and b."""
    if a == 0 or b == 0:
        return 0
    return abs(a * b) // gcd(a, b)

# Test functions
def test_factorial():
    assert factorial(0) == 1
    assert factorial(1) == 1
    assert factorial(5) == 120
    assert factorial(10) == 3628800
    try:
        factorial(-1)
        assert False, "Should raise ValueError"
    except ValueError:
        pass
    print("test_factorial passed")

def test_fibonacci():
    assert fibonacci(0) == 0
    assert fibonacci(1) == 1
    assert fibonacci(2) == 1
    assert fibonacci(5) == 5
    assert fibonacci(10) == 55
    try:
        fibonacci(-1)
        assert False, "Should raise ValueError"
    except ValueError:
        pass
    print("test_fibonacci passed")

def test_is_prime():
    assert is_prime(2) == True
    assert is_prime(3) == True
    assert is_prime(4) == False
    assert is_prime(17) == True
    assert is_prime(18) == False
    assert is_prime(1) == False
    assert is_prime(0) == False
    print("test_is_prime passed")

def test_gcd():
    assert gcd(48, 18) == 6
    assert gcd(100, 75) == 25
    assert gcd(7, 3) == 1
    assert gcd(0, 5) == 5
    assert gcd(5, 0) == 5
    print("test_gcd passed")

def test_lcm():
    assert lcm(4, 5) == 20
    assert lcm(3, 6) == 6
    assert lcm(7, 3) == 21
    assert lcm(0, 5) == 0
    print("test_lcm passed")

if __name__ == "__main__":
    test_factorial()
    test_fibonacci()
    test_is_prime()
    test_gcd()
    test_lcm()
    print("All math function tests passed!")