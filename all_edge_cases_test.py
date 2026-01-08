"""
COMPLETE TEST SUITE - 18 Edge Cases
Tests spiral_new_approach.py with all edge cases
"""
from spiral_new_approach import spiralCollection

def run_test(test_num, description, n, matrix, startRow, startCol, expected):
    """Run a single test case"""
    result = spiralCollection(n, matrix, startRow, startCol)
    result_str = ' '.join(map(str, result)) if result else "(empty)"
    expected_str = ' '.join(map(str, expected)) if expected else "(empty)"
    
    passed = result == expected
    status = "✅ PASS" if passed else "❌ FAIL"
    
    print(f"\n{status} Test {test_num}: {description}")
    print(f"  Matrix: {n}×{n}, Start: ({startRow},{startCol})")
    print(f"  Expected: {expected_str}")
    print(f"  Got:      {result_str}")
    
    if not passed:
        print(f"  ❌ MISMATCH!")
        expected_set = set(expected)
        result_set = set(result)
        missing = expected_set - result_set
        extra = result_set - expected_set
        if missing:
            print(f"     Missing: {sorted(missing)}")
        if extra:
            print(f"     Extra: {sorted(extra)}")
    
    return passed

all_passed = True

print("="*80)
print("COMPLETE EDGE CASE TEST SUITE - 18 Tests")
print("="*80)

# ========== ORIGINAL 8 TESTS ==========

# Test 1 — center start, simple 3×3
all_passed &= run_test(
    1, "Center start 3×3",
    n=3,
    matrix=[
        [1, 2, 3],
        [4, 5, 6],
        [7, 8, 9]
    ],
    startRow=1, startCol=1,
    expected=[2, 3, 5, 6, 7, 9]
)

# Test 2 — sample-style 4×4
all_passed &= run_test(
    2, "Sample 4×4",
    n=4,
    matrix=[
        [1, 2, 3, 4],
        [5, 6, 7, 8],
        [9, 10, 11, 12],
        [13, 14, 15, 16]
    ],
    startRow=1, startCol=1,
    expected=[2, 3, 5, 6, 7, 9, 11, 12, 13, 15]
)

# Test 3 — negatives & zero, start at corner
all_passed &= run_test(
    3, "Negatives & zero",
    n=3,
    matrix=[
        [0, -3, 4],
        [-2, 5, 6],
        [8, 9, 10]
    ],
    startRow=0, startCol=0,
    expected=[-3, -2, 0, 5, 6, 9]
)

# Test 4 — 5×5, start at top-left corner
all_passed &= run_test(
    4, "5×5 top-left corner",
    n=5,
    matrix=[
        [1, 2, 3, 4, 5],
        [6, 7, 8, 9, 10],
        [11, 12, 13, 14, 15],
        [16, 17, 18, 19, 20],
        [21, 22, 23, 24, 25]
    ],
    startRow=0, startCol=0,
    expected=[2, 3, 5, 6, 7, 9, 11, 12, 13, 15, 17, 18, 19, 21, 23, 24]
)

# Test 5 — 5×5, start near edge
all_passed &= run_test(
    5, "5×5 near edge",
    n=5,
    matrix=[
        [1, 2, 3, 4, 5],
        [6, 7, 8, 9, 10],
        [11, 12, 13, 14, 15],
        [16, 17, 18, 19, 20],
        [21, 22, 23, 24, 25]
    ],
    startRow=2, startCol=4,
    expected=[2, 3, 5, 6, 7, 9, 11, 12, 13, 15, 17, 18, 19, 21, 23, 24]
)

# Test 6 — duplicates, zeros, negatives (unique values only)
all_passed &= run_test(
    6, "Duplicates & negatives",
    n=5,
    matrix=[
        [3, 3, 4, 5, 6],
        [7, 8, 9, 10, 11],
        [12, -13, 0, -17, 18],
        [19, 20, 21, 22, 23],
        [24, 25, 26, 27, 28]
    ],
    startRow=2, startCol=2,
    expected=[-17, -13, 0, 3, 5, 6, 7, 9, 11, 12, 18, 19, 21, 23, 24, 27]
)

# Test 7 — all zeros (unique only)
all_passed &= run_test(
    7, "All zeros",
    n=3,
    matrix=[
        [0, 0, 0],
        [0, 0, 0],
        [0, 0, 0]
    ],
    startRow=1, startCol=1,
    expected=[0]
)

# Test 8 — primes vs non-primes edge cases
all_passed &= run_test(
    8, "Edge cases (1, -1, 997)",
    n=3,
    matrix=[
        [1, 4, -1],
        [8, 997, 6],
        [10, 12, 14]
    ],
    startRow=1, startCol=1,
    expected=[6, 12, 997]
)

# ========== NEW 10 EDGE CASES ==========

# Test 9 — Smallest grid 1×1 (prime)
all_passed &= run_test(
    9, "1×1 grid (prime 7)",
    n=1,
    matrix=[[7]],
    startRow=0, startCol=0,
    expected=[7]
)

# Test 10 — Smallest grid 1×1 (non-qualifying)
all_passed &= run_test(
    10, "1×1 grid (non-qualifying 4)",
    n=1,
    matrix=[[4]],
    startRow=0, startCol=0,
    expected=[]
)

# Test 11 — 2×2 corner start
all_passed &= run_test(
    11, "2×2 corner start",
    n=2,
    matrix=[
        [3, 5],
        [7, 9]
    ],
    startRow=0, startCol=0,
    expected=[3, 5, 7, 9]
)

# Test 12 — All non-qualifying numbers
all_passed &= run_test(
    12, "All non-qualifying",
    n=3,
    matrix=[
        [4, 8, 10],
        [14, 20, 22],
        [25, 26, 28]
    ],
    startRow=1, startCol=1,
    expected=[]
)

# Test 13 — All divisible by 3
all_passed &= run_test(
    13, "All divisible by 3",
    n=2,
    matrix=[
        [3, 6],
        [9, 12]
    ],
    startRow=0, startCol=0,
    expected=[3, 6, 9, 12]
)

# Test 14 — Large prime 997
all_passed &= run_test(
    14, "Large prime 997",
    n=2,
    matrix=[
        [997, 6],
        [10, 12]
    ],
    startRow=0, startCol=0,
    expected=[6, 12, 997]
)

# Test 15 — Duplicate qualifying numbers (unique only)
all_passed &= run_test(
    15, "Duplicate qualifying",
    n=2,
    matrix=[
        [3, 3],
        [6, 6]
    ],
    startRow=0, startCol=0,
    expected=[3, 6]
)

# Test 16 — Odd-sized, exact center start
all_passed &= run_test(
    16, "Odd-sized center",
    n=3,
    matrix=[
        [2, 4, 6],
        [8, 11, 12],
        [14, 15, 17]
    ],
    startRow=1, startCol=1,
    expected=[2, 6, 11, 12, 15, 17]
)

# Test 17 — Even-sized, off-center start
all_passed &= run_test(
    17, "Even-sized off-center",
    n=4,
    matrix=[
        [1, 2, 3, 4],
        [5, 6, 7, 8],
        [9, 10, 11, 12],
        [13, 14, 15, 16]
    ],
    startRow=0, startCol=1,
    expected=[2, 3, 5, 6, 7, 9, 11, 12, 13, 15]
)

# Test 18 — Matrix filled with 1s
all_passed &= run_test(
    18, "All 1s (non-qualifying)",
    n=3,
    matrix=[
        [1, 1, 1],
        [1, 1, 1],
        [1, 1, 1]
    ],
    startRow=1, startCol=1,
    expected=[]
)

# ========== SUMMARY ==========

print("\n" + "="*80)
if all_passed:
    print("🎉 ALL 18 TESTS PASSED!")
    print("   - Original 8 tests: ✅")
    print("   - New 10 edge cases: ✅")
else:
    print("⚠️  SOME TESTS FAILED - See details above")
print("="*80)
