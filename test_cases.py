from solution import spiralCollection

# Test case 1: Sample from problem
print("Test 1: Sample input")
n = 4
matrix = [
    [1, 2, 3, 4],
    [5, 6, 7, 8],
    [9, 10, 11, 12],
    [13, 14, 15, 16]
]
result = spiralCollection(n, matrix, 1, 1)
print(f"Result: {' '.join(map(str, result))}")
print(f"Expected: 2 3 5 6 7 9 11 12 15 (or with 13)")
print()

# Test case 2: Start from corner
print("Test 2: Start from corner (0,0)")
n = 3
matrix = [
    [2, 3, 6],
    [9, 5, 12],
    [7, 11, 13]
]
result = spiralCollection(n, matrix, 0, 0)
print(f"Result: {' '.join(map(str, result))}")
# 2(prime), 3(prime), 6(div3), 12(div3), 13(prime), 11(prime), 7(prime), 9(div3), 5(prime)
# Sorted: 2,3,5,6,7,9,11,12,13
print(f"Expected: 2 3 5 6 7 9 11 12 13")
print()

# Test case 3: Small matrix
print("Test 3: 2x2 matrix")
n = 2
matrix = [
    [2, 4],
    [6, 8]
]
result = spiralCollection(n, matrix, 0, 0)
print(f"Result: {' '.join(map(str, result))}")
# 2(prime), 4(no), 8(no), 6(div3)
# Sorted: 2,6
print(f"Expected: 2 6")
print()

# Test case 4: Single element
print("Test 4: 1x1 matrix")
n = 1
matrix = [[7]]
result = spiralCollection(n, matrix, 0, 0)
print(f"Result: {' '.join(map(str, result))}")
print(f"Expected: 7")
print()

# Test case 5: Negative numbers
print("Test 5: With negative numbers")
n = 3
matrix = [
    [-3, -5, 2],
    [6, 0, 9],
    [4, 8, 11]
]
result = spiralCollection(n, matrix, 1, 1)
print(f"Result: {' '.join(map(str, result))}")
# Starting at (1,1)=0, |-3|=3(prime,div3), |-5|=5(prime), |2|=2(prime), |9|=9(div3), |11|=11(prime), |6|=6(div3)
# Sorted: -5,-3,2,6,9,11
print(f"Expected: -5 -3 2 6 9 11")
