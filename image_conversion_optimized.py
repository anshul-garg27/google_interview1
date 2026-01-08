def minimumCost(N, A, B, C, K1, K2):
    """
    Optimized solution using greedy/simulation approach.
    Memory: O(N), Time: O(N²)
    
    Key insight: Simulate the operations and find minimum moves.
    """
    
    def count_operations(start, target, mode):
        """
        Count minimum operations by simulating the process.
        mode: 'first' or 'last'
        """
        if start == target:
            return 0
        
        current = start[:]  # Make a copy
        operations = 0
        
        if mode == 'first':
            # Keep moving first element until we match target
            while current != target:
                # Find where current[0] should be in target
                first_elem = current[0]
                
                # Find its position in target
                target_pos = target.index(first_elem)
                
                # Check if it's already in correct position
                if current[0] == target[0]:
                    # First element is correct, check rest
                    # Find first mismatch
                    found_mismatch = False
                    for i in range(N):
                        if current[i] != target[i]:
                            # Need to move current[0] out of the way
                            # or the mismatch is deeper
                            if i == 0:
                                # current[0] is correct but something else is wrong
                                # Move current[0] to position 1, it will come back
                                current = current[1:] + [current[0]]
                                operations += 1
                                found_mismatch = True
                                break
                            else:
                                # Move first element somewhere useful
                                current = current[1:] + [current[0]]
                                operations += 1
                                found_mismatch = True
                                break
                    
                    if not found_mismatch:
                        break
                else:
                    # Move first element towards its target position
                    # Remove first, insert at appropriate position
                    elem = current[0]
                    current = current[1:]
                    
                    # Insert at target position (or best guess)
                    # Greedy: try to place it correctly
                    current.insert(target_pos, elem)
                    operations += 1
                
                # Safety check to prevent infinite loop
                if operations > N:
                    break
        
        else:  # mode == 'last'
            while current != target:
                last_elem = current[-1]
                target_pos = target.index(last_elem)
                
                if current[-1] == target[-1]:
                    # Last element correct, check for other mismatches
                    found_mismatch = False
                    for i in range(N - 1, -1, -1):
                        if current[i] != target[i]:
                            if i == N - 1:
                                current = [current[-1]] + current[:-1]
                                operations += 1
                                found_mismatch = True
                                break
                            else:
                                current = [current[-1]] + current[:-1]
                                operations += 1
                                found_mismatch = True
                                break
                    
                    if not found_mismatch:
                        break
                else:
                    elem = current[-1]
                    current = current[:-1]
                    current.insert(target_pos, elem)
                    operations += 1
                
                if operations > N:
                    break
        
        return operations
    
    # Step 1: Convert A to B
    operations_A_to_B = count_operations(A, B, 'first')
    cost_A_to_B = operations_A_to_B * K1
    
    # Step 2: Convert B to C
    operations_B_to_C = count_operations(B, C, 'last')
    cost_B_to_C = operations_B_to_C * K2
    
    total_cost = cost_A_to_B + cost_B_to_C
    return total_cost


if __name__ == "__main__":
    # Read input
    N = int(input())
    A = list(map(int, input().split()))
    B = list(map(int, input().split()))
    C = list(map(int, input().split()))
    K1 = int(input())
    K2 = int(input())
    
    # Calculate and print result
    result = minimumCost(N, A, B, C, K1, K2)
    print(result)
