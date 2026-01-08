# Google Interview Solutions Summary

This workspace contains solutions to two algorithmic problems implemented in Python.

---

## Problem 1: Matrix Spiral Collection

**File:** `spiral_collection.py`

### Description
Traverse an n×n matrix in a clockwise spiral pattern starting from any position. Collect elements whose absolute value is prime or divisible by 3. Return sorted results.

### Key Features
- ✅ Clockwise spiral: RIGHT → DOWN → LEFT → UP
- ✅ Start from any index
- ✅ Collection criteria: |value| is prime OR divisible by 3
- ✅ Handles disconnected regions
- ✅ Returns sorted output

### Complexity
- **Time**: O(n² + k log k) where k = collected elements
- **Space**: O(n²)

### Sample
```
Input: 4×4 matrix, start (1,1)
Output: 2 3 5 6 7 9 11 12 13 15
```

### Files
- `spiral_collection.py` - Main solution
- `solution.py` - Importable module
- `test_cases.py` - Test suite
- `visualize.py` - Visual representation
- `trace_path.py` - Path tracer
- `README.md` - Full documentation

---

## Problem 2: Image Conversion

**File:** `image_conversion.py`

### Description
Convert image A to image C through intermediate image B. Arrays represent images as permutations of integers.

**Operations:**
- **A → B**: Move first element to any position (cost K1)
- **B → C**: Move last element to any position (cost K2)

Find minimum total cost.

### Key Features
- ✅ BFS for optimal solution
- ✅ Separate A→B and B→C transformations
- ✅ State-space exploration
- ✅ Minimum operations guaranteed

### Complexity
- **Time**: O(N! × N²) worst case
- **Space**: O(N! × N)
- **Practical**: Works for N ≤ 10

### Sample
```
Input: A=[3,2,1,4], B=[1,2,3,4], C=[1,2,4,3], K1=8, K2=5
Output: 21
```

### Files
- `image_conversion.py` - Main solution
- `image_test_input.txt` - Sample input
- `image_trace.py` - Detailed trace
- `image_tests.py` - Test suite
- `IMAGE_CONVERSION_README.md` - Full documentation

---

## Testing

### Spiral Collection
```bash
python3 spiral_collection.py < test_input.txt
python3 test_cases.py
python3 visualize.py
```

### Image Conversion
```bash
python3 image_conversion.py < image_test_input.txt
python3 image_tests.py
python3 image_trace.py
```

---

## Status

| Problem | Status | Tests | Output |
|---------|--------|-------|--------|
| Matrix Spiral Collection | ✅ Complete | ✅ All Pass | Correct |
| Image Conversion | ✅ Complete | ✅ All Pass | Correct |

---

## File Structure

```
google interview1/
├── spiral_collection.py          # Problem 1: Main solution
├── solution.py                    # Problem 1: Module version
├── test_input.txt                 # Problem 1: Sample input
├── test_cases.py                  # Problem 1: Tests
├── visualize.py                   # Problem 1: Visualization
├── trace_path.py                  # Problem 1: Path tracer
├── README.md                      # Problem 1: Documentation
│
├── image_conversion.py            # Problem 2: Main solution
├── image_test_input.txt           # Problem 2: Sample input
├── image_trace.py                 # Problem 2: Detailed trace
├── image_tests.py                 # Problem 2: Tests
├── IMAGE_CONVERSION_README.md     # Problem 2: Documentation
│
└── SOLUTIONS_SUMMARY.md           # This file
```

---

## Key Algorithms Used

### Problem 1 (Spiral)
- **Spiral Traversal**: Directional state machine
- **Prime Detection**: Trial division
- **Collection Filter**: Mathematical criteria
- **Sorting**: Built-in sort

### Problem 2 (Image Conversion)
- **BFS**: Breadth-First Search for shortest path
- **State Space Search**: Permutation exploration
- **Dynamic Programming**: Memoization via visited set
- **Optimal Substructure**: Independent transformations

---

## Notes

- Both solutions are optimized for correctness and readability
- Comprehensive test suites included
- Detailed documentation and visualization tools provided
- All sample inputs produce expected outputs

**All tests passing! ✅**
