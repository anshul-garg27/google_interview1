"""
Test cases for Image Conversion problem
"""
from image_conversion import minimumCost

def test_case(name, N, A, B, C, K1, K2, expected):
    result = minimumCost(N, A, B, C, K1, K2)
    status = "✓ PASS" if result == expected else "✗ FAIL"
    print(f"{status} | {name}")
    print(f"  Input: N={N}, A={A}, B={B}, C={C}, K1={K1}, K2={K2}")
    print(f"  Expected: {expected}, Got: {result}")
    if result != expected:
        print(f"  ERROR: Mismatch!")
    print()
    return result == expected

# Run tests
print("=" * 70)
print("IMAGE CONVERSION - TEST SUITE")
print("=" * 70)
print()

all_passed = True

# Test 1: Sample from problem
all_passed &= test_case(
    "Sample Test",
    N=4,
    A=[3, 2, 1, 4],
    B=[1, 2, 3, 4],
    C=[1, 2, 4, 3],
    K1=8,
    K2=5,
    expected=21
)

# Test 2: Already equal (A == B == C)
all_passed &= test_case(
    "All Equal",
    N=3,
    A=[1, 2, 3],
    B=[1, 2, 3],
    C=[1, 2, 3],
    K1=10,
    K2=20,
    expected=0
)

# Test 3: A == B, only need B → C
all_passed &= test_case(
    "A equals B",
    N=3,
    A=[1, 2, 3],
    B=[1, 2, 3],
    C=[1, 3, 2],
    K1=5,
    K2=7,
    expected=7  # 1 operation: move 3 to position 1
)

# Test 4: B == C, only need A → B
all_passed &= test_case(
    "B equals C",
    N=3,
    A=[3, 1, 2],
    B=[1, 2, 3],
    C=[1, 2, 3],
    K1=4,
    K2=10,
    expected=4  # 1 operation: move 3 to position 2
)

# Test 5: Small array
all_passed &= test_case(
    "Small Array (N=2)",
    N=2,
    A=[2, 1],
    B=[1, 2],
    C=[2, 1],
    K1=3,
    K2=4,
    expected=7  # 1 op A→B (cost 3) + 1 op B→C (cost 4)
)

# Test 6: Single element
all_passed &= test_case(
    "Single Element",
    N=1,
    A=[5],
    B=[5],
    C=[5],
    K1=100,
    K2=200,
    expected=0
)

print("=" * 70)
if all_passed:
    print("✓ ALL TESTS PASSED")
else:
    print("✗ SOME TESTS FAILED")
print("=" * 70)
