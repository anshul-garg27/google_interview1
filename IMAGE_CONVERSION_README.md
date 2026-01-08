# Image Conversion Problem

## Problem Statement

Given three images A, B, and C (represented as arrays of N integers), convert image A to image C. However, direct conversion from A to C is not possible, so you must:
1. First convert A → B
2. Then convert B → C

### Conversion Operations

**A → B Conversion:**
- Always select the **first** element (pixel) of array A
- Either append it at the end OR insert it at any index
- Each operation costs **K1**

**B → C Conversion:**
- Always select the **last** element (pixel) of array B
- Either append it at the beginning OR insert it at any index
- Each operation costs **K2**

### Goal
Calculate the **minimum cost** to convert image A to image C.

## Solution Approach

### Algorithm
Uses **BFS (Breadth-First Search)** to find the minimum number of operations:

1. **A → B Transformation:**
   - Start with array A
   - For each state, try moving the first element to all possible positions
   - Use BFS to find shortest path to B
   - Cost = (number of operations) × K1

2. **B → C Transformation:**
   - Start with array B
   - For each state, try moving the last element to all possible positions
   - Use BFS to find shortest path to C
   - Cost = (number of operations) × K2

3. **Total Cost = (A → B cost) + (B → C cost)**

### Complexity
- **Time**: O(N! × N²) in worst case (state space exploration)
- **Space**: O(N! × N) for visited states
- **Practical**: Works well for small N (≤ 10)

## Example

### Input
```
4
3 2 1 4
1 2 3 4
1 2 4 3
8
5
```

### Explanation

**Given:**
- N = 4
- A = [3, 2, 1, 4]
- B = [1, 2, 3, 4]
- C = [1, 2, 4, 3]
- K1 = 8
- K2 = 5

**Step 1: A → B (move first element)**

Operation 1: Move 3 (first) to position 2
- [3, 2, 1, 4] → [2, 1, 3, 4]
- Cost: 8

Operation 2: Move 2 (first) to position 1
- [2, 1, 3, 4] → [1, 2, 3, 4] = B
- Cost: 8

Total A → B: 2 × 8 = **16**

**Step 2: B → C (move last element)**

Operation 1: Move 4 (last) to position 2
- [1, 2, 3, 4] → [1, 2, 4, 3] = C
- Cost: 5

Total B → C: 1 × 5 = **5**

**Total Cost: 16 + 5 = 21**

### Output
```
21
```

## Usage

### Run with input file:
```bash
python3 image_conversion.py < image_test_input.txt
```

### Run trace (detailed steps):
```bash
python3 image_trace.py
```

### Run test suite:
```bash
python3 image_tests.py
```

## Files

- **`image_conversion.py`** - Main solution
- **`image_test_input.txt`** - Sample input
- **`image_trace.py`** - Detailed step-by-step trace
- **`image_tests.py`** - Comprehensive test cases
- **`IMAGE_CONVERSION_README.md`** - This file

## Input Format

```
N                           # Size of arrays
A[0] A[1] ... A[N-1]       # Image A pixels
B[0] B[1] ... B[N-1]       # Image B pixels
C[0] C[1] ... C[N-1]       # Image C pixels
K1                          # Cost per operation (A → B)
K2                          # Cost per operation (B → C)
```

## Output Format

```
minimum_cost                # Single integer
```

## Constraints

- 1 ≤ N ≤ 10⁵
- 1 ≤ A[i], B[i], C[i] ≤ N
- A, B, C are permutations of integers 1 through N
- 1 ≤ K1, K2 ≤ 10⁴

## Key Insights

1. **BFS guarantees minimum operations** - First solution found is optimal
2. **State space is finite** - N! possible permutations maximum
3. **Independent subproblems** - A→B and B→C solved separately
4. **Optimal substructure** - Minimum total = minimum A→B + minimum B→C

## Test Cases

✅ Sample test (N=4): **21**  
✅ All equal (A=B=C): **0**  
✅ Partial equality tests  
✅ Small arrays (N=1, N=2)  
✅ Edge cases

All tests passing!
