# Matrix Spiral Collection

## Problem Statement

Given an n×n matrix, traverse it in a clockwise spiral pattern starting from a specified position. Collect elements whose absolute value is either **prime** or **divisible by 3**, and return them sorted in ascending order.

### Spiral Pattern
- **Direction**: Clockwise (right → down → left → up)
- **Starting point**: Any position (startRow, startCol)
- **Behavior**: Move in current direction until hitting an edge or visited cell, then turn clockwise

### Collection Criteria
An element is collected if its absolute value:
1. Is a prime number, OR
2. Is divisible by 3 (and not zero)

## Solution Approach

### Algorithm
1. **Initialize**: Mark starting position as visited, collect if it meets criteria
2. **Spiral Traversal**:
   - Move in current direction (starting with RIGHT)
   - If blocked, try turning clockwise (up to 4 directions)
   - If all 4 directions blocked, find next unvisited cell and restart spiral
3. **Collection**: Check each visited cell against criteria
4. **Output**: Sort collected elements in ascending order

### Time Complexity
- **O(n²)**: Visit each cell once
- **O(k log k)**: Sort collected elements (k ≤ n²)
- **Total**: O(n² + k log k)

### Space Complexity
- **O(n²)**: Visited array
- **O(k)**: Collected elements array
- **Total**: O(n²)

## Example

### Input
```
4
1 2 3 4
5 6 7 8
9 10 11 12
13 14 15 16
1
1
```

### Traversal Path
Starting at (1,1) = 6:
```
6 → 7 → 8 → 12 → 16 → 15 → 14 → 13 → 9 → 5 → 1 → 2 → 3 → 4 → 10 → 11
```

### Collection Analysis
| Value | |value| | Prime? | Div by 3? | Collect? |
|-------|---------|--------|-----------|----------|
| 6     | 6       | No     | Yes       | ✓        |
| 7     | 7       | Yes    | No        | ✓        |
| 8     | 8       | No     | No        | ✗        |
| 12    | 12      | No     | Yes       | ✓        |
| 16    | 16      | No     | No        | ✗        |
| 15    | 15      | No     | Yes       | ✓        |
| 14    | 14      | No     | No        | ✗        |
| 13    | 13      | Yes    | No        | ✓        |
| 9     | 9       | No     | Yes       | ✓        |
| 5     | 5       | Yes    | No        | ✓        |
| 1     | 1       | No     | No        | ✗        |
| 2     | 2       | Yes    | No        | ✓        |
| 3     | 3       | Yes    | Yes       | ✓        |
| 4     | 4       | No     | No        | ✗        |
| 10    | 10      | No     | No        | ✗        |
| 11    | 11      | Yes    | No        | ✓        |

### Output
```
2 3 5 6 7 9 11 12 13 15
```

## Usage

### Run with input file:
```bash
python3 spiral_collection.py < test_input.txt
```

### Run test cases:
```bash
python3 test_cases.py
```

### Import as module:
```python
from solution import spiralCollection

result = spiralCollection(n, matrix, startRow, startCol)
```

## Files

- `spiral_collection.py` - Main solution file (standalone)
- `solution.py` - Solution as importable module
- `test_input.txt` - Sample input
- `test_cases.py` - Comprehensive test suite
- `README.md` - This file

## Notes

- The solution handles disconnected regions (restarts spiral if needed)
- Works with negative numbers (uses absolute value)
- Handles edge cases: 1×1 matrices, corner starts, etc.
