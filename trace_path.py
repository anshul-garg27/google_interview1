"""
Trace the exact spiral path to verify correctness
"""

def trace_spiral(n, matrix, startRow, startCol):
    """Trace and display the spiral path step by step"""
    visited = [[False] * n for _ in range(n)]
    path = []
    
    # Directions: right, down, left, up (clockwise)
    directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]
    direction_names = ["RIGHT", "DOWN", "LEFT", "UP"]
    
    row, col = startRow, startCol
    visited[row][col] = True
    path.append((row, col, matrix[row][col]))
    print(f"START at ({row},{col}) = {matrix[row][col]}")
    
    direction_idx = 0
    total_cells = n * n
    visited_count = 1
    
    while visited_count < total_cells:
        dr, dc = directions[direction_idx]
        new_row = row + dr
        new_col = col + dc
        
        # Try to move in current direction
        if (0 <= new_row < n and 0 <= new_col < n and not visited[new_row][new_col]):
            row, col = new_row, new_col
            visited[row][col] = True
            visited_count += 1
            path.append((row, col, matrix[row][col]))
            print(f"  → Continue {direction_names[direction_idx]} to ({row},{col}) = {matrix[row][col]}")
        else:
            # Blocked - try turning clockwise
            print(f"  ✗ Blocked going {direction_names[direction_idx]}", end="")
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
                    path.append((row, col, matrix[row][col]))
                    print(f" → Turn to {direction_names[direction_idx]}, move to ({row},{col}) = {matrix[row][col]}")
                    turned = True
                    break
            
            if not turned:
                print(f" → All directions blocked!")
                # Find next unvisited cell
                found_new_start = False
                for r in range(n):
                    for c in range(n):
                        if not visited[r][c]:
                            row, col = r, c
                            visited[row][col] = True
                            visited_count += 1
                            path.append((row, col, matrix[row][col]))
                            direction_idx = 0
                            found_new_start = True
                            print(f"  → Jump to next unvisited ({row},{col}) = {matrix[row][col]}, reset to RIGHT")
                            break
                    if found_new_start:
                        break
                
                if not found_new_start:
                    break
    
    print(f"\n{'='*60}")
    print(f"Complete Path: {' → '.join(str(val) for r, c, val in path)}")
    print(f"Expected Path: 6→7→8→12→16→15→14→13→9→5→1→2→3→4→10→11")
    print(f"Match: {' → '.join(str(val) for r, c, val in path) == '6 → 7 → 8 → 12 → 16 → 15 → 14 → 13 → 9 → 5 → 1 → 2 → 3 → 4 → 10 → 11'}")
    return path


# Test with sample
n = 4
matrix = [
    [1, 2, 3, 4],
    [5, 6, 7, 8],
    [9, 10, 11, 12],
    [13, 14, 15, 16]
]

print("Matrix:")
for row in matrix:
    print("  ", row)
print()

trace_spiral(n, matrix, 1, 1)
