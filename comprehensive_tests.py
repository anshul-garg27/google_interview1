"""
Comprehensive test suite for spiral collection with 8 test cases
"""
from spiral_new_approach import spiralCollection

def run_test(test_num, n, matrix, startRow, startCol, expected):
    """Run a single test case"""
    result = spiralCollection(n, matrix, startRow, startCol)
    result_str = ' '.join(map(str, result))
    expected_str = ' '.join(map(str, expected))
    
    passed = result == expected
    status = "✅ PASS" if passed else "❌ FAIL"
    
    print(f"\n{status} Test {test_num}")
    print(f"  Matrix: {n}×{n}, Start: ({startRow},{startCol})")
    print(f"  Expected: {expected_str}")
    print(f"  Got:      {result_str}")
    
    if not passed:
        print(f"  ❌ MISMATCH!")
        # Show difference
        expected_set = set(expected)
        result_set = set(result)
        missing = expected_set - result_set
        extra = result_set - expected_set
        if missing:
            print(f"     Missing: {missing}")
        if extra:
            print(f"     Extra: {extra}")
    
    return passed

# Test cases
all_passed = True

print("="*70)
print("COMPREHENSIVE SPIRAL COLLECTION TEST SUITE")
print("="*70)

# Test 1 — center start, simple 3×3
all_passed &= run_test(
    1,
    n=3,
    matrix=[
        [1, 2, 3],
        [4, 5, 6],
        [7, 8, 9]
    ],
    startRow=1,
    startCol=1,
    expected=[2, 3, 5, 6, 7, 9]
)

# Test 2 — sample-style 4×4
all_passed &= run_test(
    2,
    n=4,
    matrix=[
        [1, 2, 3, 4],
        [5, 6, 7, 8],
        [9, 10, 11, 12],
        [13, 14, 15, 16]
    ],
    startRow=1,
    startCol=1,
    expected=[2, 3, 5, 6, 7, 9, 11, 12, 13, 15]
)

# Test 3 — negatives & zero, start at corner
all_passed &= run_test(
    3,
    n=3,
    matrix=[
        [0, -3, 4],
        [-2, 5, 6],
        [8, 9, 10]
    ],
    startRow=0,
    startCol=0,
    expected=[-3, -2, 0, 5, 6, 9]
)

# Test 4 — 5×5, start at top-left corner
all_passed &= run_test(
    4,
    n=5,
    matrix=[
        [1, 2, 3, 4, 5],
        [6, 7, 8, 9, 10],
        [11, 12, 13, 14, 15],
        [16, 17, 18, 19, 20],
        [21, 22, 23, 24, 25]
    ],
    startRow=0,
    startCol=0,
    expected=[2, 3, 5, 6, 7, 9, 11, 12, 13, 15, 17, 18, 19, 21, 23, 24]
)

# Test 5 — 5×5, start near edge (row 2, col 4)
all_passed &= run_test(
    5,
    n=5,
    matrix=[
        [1, 2, 3, 4, 5],
        [6, 7, 8, 9, 10],
        [11, 12, 13, 14, 15],
        [16, 17, 18, 19, 20],
        [21, 22, 23, 24, 25]
    ],
    startRow=2,
    startCol=4,
    expected=[2, 3, 5, 6, 7, 9, 11, 12, 13, 15, 17, 18, 19, 21, 23, 24]
)

# Test 6 — duplicates, zeros, negatives
all_passed &= run_test(
    6,
    n=5,
    matrix=[
        [3, 3, 4, 5, 6],
        [7, 8, 9, 10, 11],
        [12, -13, 0, -17, 18],
        [19, 20, 21, 22, 23],
        [24, 25, 26, 27, 28]
    ],
    startRow=2,
    startCol=2,
    expected=[-17, -13, 0, 3, 3, 5, 6, 7, 9, 11, 12, 18, 19, 21, 23, 24, 27]
)

# Test 7 — all zeros
all_passed &= run_test(
    7,
    n=3,
    matrix=[
        [0, 0, 0],
        [0, 0, 0],
        [0, 0, 0]
    ],
    startRow=1,
    startCol=1,
    expected=[0, 0, 0, 0, 0, 0, 0, 0, 0]
)

# Test 8 — primes vs non-primes edge cases
all_passed &= run_test(
    8,
    n=3,
    matrix=[
        [1, 4, -1],
        [8, 997, 6],
        [10, 12, 14]
    ],
    startRow=1,
    startCol=1,
    expected=[6, 12, 997]
)

print("\n" + "="*70)
if all_passed:
    print("🎉 ALL 8 TESTS PASSED!")
else:
    print("⚠️  SOME TESTS FAILED - See details above")
print("="*70)
