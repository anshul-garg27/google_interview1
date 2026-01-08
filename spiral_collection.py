def spiralCollection(n, matrix, startRow, startCol):
    """
    Traverse matrix in a clockwise expanding spiral starting from (startRow, startCol).
    Uses an elegant expanding square pattern: 1 right, 1 down, 2 left, 2 up, 3 right, 3 down, ...
    Collect elements whose absolute value is prime or divisible by 3.
    Return collected elements sorted in ascending order.
    
    Time: O(n²), Space: O(n²)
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
    
    collected = []
    visited = [[False] * n for _ in range(n)]
    
    # Directions: right, down, left, up (clockwise)
    directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]
    
    # Start at the given position
    row, col = startRow, startCol
    visited[row][col] = True
    
    # Check and collect starting element
    if should_collect(matrix[row][col]):
        collected.append(matrix[row][col])
    
    # Spiral expansion variables
    steps_in_direction = 1  # Start with 1 step
    direction_idx = 0  # Start going right
    total_cells = n * n
    cells_visited = 1
    
    # Expand outward in a spiral pattern
    while cells_visited < total_cells:
        # Execute two directions with the same step count (e.g., right-down, left-up)
        for _ in range(2):
            # Move 'steps_in_direction' times in current direction
            for _ in range(steps_in_direction):
                if cells_visited >= total_cells:
                    break
                
                # Calculate next position
                delta_row, delta_col = directions[direction_idx]
                row += delta_row
                col += delta_col
                
                # Check if position is valid and unvisited
                if 0 <= row < n and 0 <= col < n and not visited[row][col]:
                    visited[row][col] = True
                    cells_visited += 1
                    
                    # Check and collect element
                    if should_collect(matrix[row][col]):
                        collected.append(matrix[row][col])
            
            # Turn clockwise to next direction
            direction_idx = (direction_idx + 1) % 4
            
            if cells_visited >= total_cells:
                break
        
        # After two directions, increase step count for next pair
        steps_in_direction += 1
    
    # Return sorted unique values
    return sorted(set(collected))


if __name__ == "__main__":
    # Read input
    n = int(input())
    matrix = [list(map(int, input().split())) for i in range(n)]
    startRow = int(input())
    startCol = int(input())
    
    # Call function and print output
    out_ = spiralCollection(n, matrix, startRow, startCol)
    print(' '.join(map(str, out_)))
