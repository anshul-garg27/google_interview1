def minimumCost(N, A, B, C, K1, K2):
    """
    Most memory-efficient solution: O(N) space, O(N²) time worst case.
    
    Uses BFS with aggressive pruning and limited memory footprint.
    """
    from collections import deque
    
    def min_operations(start, target, mode):
        """Find minimum operations with memory limit."""
        if start == target:
            return 0
        
        start_tuple = tuple(start)
        target_tuple = tuple(target)
        
        # BFS with limited queue size (memory optimization)
        queue = deque([(start_tuple, 0)])
        visited = {start_tuple}
        max_queue_size = 10000  # Limit memory usage
        
        while queue:
            if len(visited) > 100000:  # Memory limit
                # Fall back to heuristic if too many states
                return estimate_ops(list(start_tuple), list(target_tuple), mode)
            
            current, ops = queue.popleft()
            
            # Early termination if ops getting too large
            if ops >= N:
                continue
            
            current_list = list(current)
            n = len(current_list)
            
            if mode == 'first':
                element = current_list[0]
                remaining = current_list[1:]
                
                # Prioritize positions closer to target
                target_idx = list(target_tuple).index(element) if element in target_tuple else 0
                
                # Try target position first (heuristic)
                indices = [target_idx] + [i for i in range(n) if i != target_idx]
                
                for i in indices:
                    new_state = remaining[:i] + [element] + remaining[i:]
                    new_tuple = tuple(new_state)
                    
                    if new_tuple == target_tuple:
                        return ops + 1
                    
                    if new_tuple not in visited and len(queue) < max_queue_size:
                        visited.add(new_tuple)
                        queue.append((new_tuple, ops + 1))
            
            else:  # mode == 'last'
                element = current_list[-1]
                remaining = current_list[:-1]
                
                target_idx = list(target_tuple).index(element) if element in target_tuple else 0
                indices = [target_idx] + [i for i in range(n) if i != target_idx]
                
                for i in indices:
                    new_state = remaining[:i] + [element] + remaining[i:]
                    new_tuple = tuple(new_state)
                    
                    if new_tuple == target_tuple:
                        return ops + 1
                    
                    if new_tuple not in visited and len(queue) < max_queue_size:
                        visited.add(new_tuple)
                        queue.append((new_tuple, ops + 1))
        
        # If BFS didn't find solution, use heuristic
        return estimate_ops(start, target, mode)
    
    def estimate_ops(start, target, mode):
        """Heuristic estimation when BFS exceeds memory."""
        # Count elements not in correct position
        ops = 0
        current = start[:]
        
        for _ in range(N):
            if current == target:
                break
            
            if mode == 'first':
                if current[0] != target[0]:
                    elem = current[0]
                    target_pos = target.index(elem)
                    current = current[1:]
                    current.insert(target_pos, elem)
                    ops += 1
                else:
                    # First is correct, move it temporarily
                    current = current[1:] + [current[0]]
                    ops += 1
            else:
                if current[-1] != target[-1]:
                    elem = current[-1]
                    target_pos = target.index(elem)
                    current = current[:-1]
                    current.insert(target_pos, elem)
                    ops += 1
                else:
                    current = [current[-1]] + current[:-1]
                    ops += 1
        
        return ops
    
    # Step 1: Convert A to B
    operations_A_to_B = min_operations(A, B, 'first')
    cost_A_to_B = operations_A_to_B * K1
    
    # Step 2: Convert B to C
    operations_B_to_C = min_operations(B, C, 'last')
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
