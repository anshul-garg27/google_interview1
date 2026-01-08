def spiralCollection(n, matrix, startRow, startCol):
    """
    Traverse matrix in a clockwise spiral starting from (startRow, startCol).
    Collect elements whose absolute value is prime or divisible by 3.
    Return collected elements sorted in ascending order.
    """
    def is_prime(num):
        """Check if a number is prime"""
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
        """Check if absolute value is prime or divisible by 3"""
        abs_val = abs(value)
        return is_prime(abs_val) or (abs_val % 3 == 0)
    
    visited = [[False] * n for _ in range(n)]
    collected = []
    
    # Directions: right, down, left, up (clockwise)
    directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]
    
    # Start at the given position
    row, col = startRow, startCol
    visited[row][col] = True
    if should_collect(matrix[row][col]):
        collected.append(matrix[row][col])
    
    # Spiral traversal: keep going in current direction until hit edge/visited, then turn clockwise
    direction_idx = 0  # Start going right
    total_cells = n * n
    visited_count = 1
    
    while visited_count < total_cells:
        dr, dc = directions[direction_idx]
        new_row = row + dr
        new_col = col + dc
        
        # Check if we can continue in current direction
        if (0 <= new_row < n and 0 <= new_col < n and 
            not visited[new_row][new_col]):
            # Move in current direction
            row, col = new_row, new_col
            visited[row][col] = True
            visited_count += 1
            if should_collect(matrix[row][col]):
                collected.append(matrix[row][col])
        else:
            # Can't move in current direction, try turning clockwise
            # Try up to 4 times to find a valid direction
            turned = False
            for _ in range(4):
                direction_idx = (direction_idx + 1) % 4
                dr, dc = directions[direction_idx]
                new_row = row + dr
                new_col = col + dc
                
                if (0 <= new_row < n and 0 <= new_col < n and 
                    not visited[new_row][new_col]):
                    # Found a valid direction after turning
                    row, col = new_row, new_col
                    visited[row][col] = True
                    visited_count += 1
                    if should_collect(matrix[row][col]):
                        collected.append(matrix[row][col])
                    turned = True
                    break
            
            if not turned:
                # Can't move from current position
                # Find the next unvisited cell and restart spiral from there
                found_new_start = False
                for r in range(n):
                    for c in range(n):
                        if not visited[r][c]:
                            row, col = r, c
                            visited[row][col] = True
                            visited_count += 1
                            if should_collect(matrix[row][col]):
                                collected.append(matrix[row][col])
                            direction_idx = 0  # Reset to right direction
                            found_new_start = True
                            break
                    if found_new_start:
                        break
                
                if not found_new_start:
                    # No unvisited cells remain
                    break
    
    # Sort collected elements in ascending order
    collected.sort()
    return collected


if __name__ == "__main__":
    # Read input
    n = int(input())
    matrix = [list(map(int, input().split())) for i in range(n)]
    startRow = int(input())
    startCol = int(input())
    
    # Call function and print output
    out_ = spiralCollection(n, matrix, startRow, startCol)
    print(' '.join(map(str, out_)))
