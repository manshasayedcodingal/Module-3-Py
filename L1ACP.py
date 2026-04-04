def circumference(radius):
    pi = 3.14
    result = 2 * pi * radius
    return result

# Example usage
r = int(input("Please enter radius of the circle you want to calculate circumference for: "))
print("Circumference is:", circumference(r))