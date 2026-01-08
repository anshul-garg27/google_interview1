"""
Trace the image conversion steps
"""
from collections import deque

def trace_transform(start, target, mode, cost_per_op):
    """Trace and display transformation steps"""
    start_tuple = tuple(start)
    target_tuple = tuple(target)
    
    if start_tuple == target_tuple:
        print(f"Already equal! No operations needed.")
        return 0, []
    
    queue = deque([(start_tuple, 0, [])])  # (state, ops, path)
    visited = {start_tuple}
    
    while queue:
        current, ops, path = queue.popleft()
        current_list = list(current)
        n = len(current_list)
        
        if mode == 'first':
            element = current_list[0]
            remaining = current_list[1:]
            
            for i in range(n):
                new_state = remaining[:i] + [element] + remaining[i:]
                new_tuple = tuple(new_state)
                
                action = f"Move {element} (first) to position {i}"
                new_path = path + [(new_state, action)]
                
                if new_tuple == target_tuple:
                    return ops + 1, new_path
                
                if new_tuple not in visited:
                    visited.add(new_tuple)
                    queue.append((new_tuple, ops + 1, new_path))
        
        else:  # mode == 'last'
            element = current_list[-1]
            remaining = current_list[:-1]
            
            for i in range(n):
                new_state = remaining[:i] + [element] + remaining[i:]
                new_tuple = tuple(new_state)
                
                action = f"Move {element} (last) to position {i}"
                new_path = path + [(new_state, action)]
                
                if new_tuple == target_tuple:
                    return ops + 1, new_path
                
                if new_tuple not in visited:
                    visited.add(new_tuple)
                    queue.append((new_tuple, ops + 1, new_path))
    
    return 0, []


# Test with sample
N = 4
A = [3, 2, 1, 4]
B = [1, 2, 3, 4]
C = [1, 2, 4, 3]
K1 = 8
K2 = 5

print("=" * 70)
print("IMAGE CONVERSION PROBLEM - DETAILED TRACE")
print("=" * 70)
print()

print(f"Given:")
print(f"  N = {N}")
print(f"  A = {A}")
print(f"  B = {B}")
print(f"  C = {C}")
print(f"  K1 = {K1} (cost per operation A → B)")
print(f"  K2 = {K2} (cost per operation B → C)")
print()

# Step 1: A → B
print("=" * 70)
print("STEP 1: Convert A to B (move FIRST element)")
print("=" * 70)
print(f"Start: {A}")
print(f"Target: {B}")
print()

ops_A_to_B, path_A_to_B = trace_transform(A, B, 'first', K1)

if path_A_to_B:
    for i, (state, action) in enumerate(path_A_to_B, 1):
        print(f"Operation {i}: {action}")
        print(f"  Result: {state}")
        print(f"  Cost: {K1}")
        print()

cost_A_to_B = ops_A_to_B * K1
print(f"Total operations: {ops_A_to_B}")
print(f"Total cost A → B: {ops_A_to_B} × {K1} = {cost_A_to_B}")
print()

# Step 2: B → C
print("=" * 70)
print("STEP 2: Convert B to C (move LAST element)")
print("=" * 70)
print(f"Start: {B}")
print(f"Target: {C}")
print()

ops_B_to_C, path_B_to_C = trace_transform(B, C, 'last', K2)

if path_B_to_C:
    for i, (state, action) in enumerate(path_B_to_C, 1):
        print(f"Operation {i}: {action}")
        print(f"  Result: {state}")
        print(f"  Cost: {K2}")
        print()

cost_B_to_C = ops_B_to_C * K2
print(f"Total operations: {ops_B_to_C}")
print(f"Total cost B → C: {ops_B_to_C} × {K2} = {cost_B_to_C}")
print()

# Final result
print("=" * 70)
print("FINAL RESULT")
print("=" * 70)
print(f"Cost A → B: {cost_A_to_B}")
print(f"Cost B → C: {cost_B_to_C}")
print(f"Total cost: {cost_A_to_B} + {cost_B_to_C} = {cost_A_to_B + cost_B_to_C}")
print(f"Expected: 21")
print(f"Match: {cost_A_to_B + cost_B_to_C == 21} ✓" if cost_A_to_B + cost_B_to_C == 21 else "")
