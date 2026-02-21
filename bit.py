def rightmost_set_bit(n):
    if n == 0:
        return None
    return n & -n

num = int(input("Enter a number: "))
result = rightmost_set_bit(num)

if result is None:
    print("No set bit found (number is 0)")
else:
    print(f"The rightmost set bit value is {result}")
