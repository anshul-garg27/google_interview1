"""
Visualize the spiral traversal path
"""
from solution import spiralCollection

def visualize_spiral(n, matrix, startRow, startCol):
    """Visualize the spiral traversal with step numbers"""
    
    def is_prime(num):
        if num < 2:
            return False
        if num == 2:
            return True
        if num % 2 == 0:
            return False
        for i in range(3, int(num**0.5) + 1, 2):
            if num % i == 0:
                return False
        return True
    
    def should_collect(value):
        abs_val = abs(value)
        return is_prime(abs_val) or (abs_val % 3 == 0 and abs_val != 0)
    
    visited = [[False] * n for _ in range(n)]
    order = [[0] * n for _ in range(n)]
    directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]
    
    row, col = startRow, startCol
    visited[row][col] = True
    order[row][col] = 1
    step = 1
    
    direction_idx = 0
    total_cells = n * n
    visited_count = 1
    
    while visited_count < total_cells:
        dr, dc = directions[direction_idx]
        new_row = row + dr
        new_col = col + dc
        
        if (0 <= new_row < n and 0 <= new_col < n and not visited[new_row][new_col]):
            row, col = new_row, new_col
            visited[row][col] = True
            visited_count += 1
            step += 1
            order[row][col] = step
        else:
            turned = False
            for _ in range(4):
                direction_idx = (direction_idx + 1) % 4
                dr, dc = directions[direction_idx]
                new_row = row + dr
                new_col = col + dc
                
                if (0 <= new_row < n and 0 <= new_col < n and not visited[new_row][new_col]):
                    row, col = new_row, new_col
                    visited[row][col] = True
                    visited_count += 1
                    step += 1
                    order[row][col] = step
                    turned = True
                    break
            
            if not turned:
                found_new_start = False
                for r in range(n):
                    for c in range(n):
                        if not visited[r][c]:
                            row, col = r, c
                            visited[row][col] = True
                            visited_count += 1
                            step += 1
                            order[row][col] = step
                            direction_idx = 0
                            found_new_start = True
                            break
                    if found_new_start:
                        break
                
                if not found_new_start:
                    break
    
    # Print matrix with values
    print("Original Matrix:")
    print("=" * (6 * n))
    for i in range(n):
        print("  ".join(f"{matrix[i][j]:4}" for j in range(n)))
    print()
    
    # Print traversal order
    print("Traversal Order:")
    print("=" * (6 * n))
    for i in range(n):
        print("  ".join(f"{order[i][j]:4}" for j in range(n)))
    print()
    
    # Print which elements are collected
    print("Collection Status (✓ = collected):")
    print("=" * (6 * n))
    for i in range(n):
        row_str = []
        for j in range(n):
            val = matrix[i][j]
            symbol = "✓" if should_collect(val) else "✗"
            row_str.append(f"{val:3}{symbol}")
        print("  ".join(row_str))
    print()
    
    # Call actual function
    result = spiralCollection(n, matrix, startRow, startCol)
    print(f"Final Result: {' '.join(map(str, result))}")
    return result


# Test with sample input
if __name__ == "__main__":
    print("Matrix Spiral Collection - Visualization")
    print("=" * 50)
    print()
    
    n = 4
    matrix = [
        [1, 2, 3, 4],
        [5, 6, 7, 8],
        [9, 10, 11, 12],
        [13, 14, 15, 16]
    ]
    startRow, startCol = 1, 1
    
    print(f"Matrix size: {n}×{n}")
    print(f"Starting position: ({startRow}, {startCol}) = {matrix[startRow][startCol]}")
    print()
    
    visualize_spiral(n, matrix, startRow, startCol)
