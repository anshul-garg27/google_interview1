def trace_operations(start, target, mode):
    """Trace the greedy operations step by step."""
    if start == target:
        return 0
    
    current = start[:]
    operations = 0
    
    print(f"Start: {current}")
    print(f"Target: {target}")
    print(f"Mode: {mode}")
    print()
    
    max_ops = len(start) * len(start)
    
    while current != target and operations < max_ops and operations < 15:  # Limit trace to 15 steps
        if mode == 'first':
            elem = current[0]
            target_idx = target.index(elem)
            current = current[1:]
            current.insert(target_idx, elem)
            operations += 1
            print(f"Op {operations}: Move {elem} (first) to position {target_idx}")
            print(f"   Result: {current}")
        else:
            elem = current[-1]
            target_idx = target.index(elem)
            current = current[:-1]
            current.insert(target_idx, elem)
            operations += 1
            print(f"Op {operations}: Move {elem} (last) to position {target_idx}")
            print(f"   Result: {current}")
    
    if current == target:
        print(f"\n✓ Reached target in {operations} operations")
    else:
        print(f"\n... (continuing, showing first 15 ops)")
    
    # Continue counting without printing
    while current != target and operations < max_ops:
        if mode == 'first':
            elem = current[0]
            target_idx = target.index(elem)
            current = current[1:]
            current.insert(target_idx, elem)
            operations += 1
        else:
            elem = current[-1]
            target_idx = target.index(elem)
            current = current[:-1]
            current.insert(target_idx, elem)
            operations += 1
    
    return operations


# Test A→B transformation
A = [2, 1, 4, 3, 6, 5, 8, 7, 10, 9]
B = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

print("="*60)
print("A → B Transformation (move FIRST element)")
print("="*60)
ops_AB = trace_operations(A, B, 'first')
print(f"\nTotal A→B: {ops_AB} operations × 5688 = {ops_AB * 5688}")

print("\n" + "="*60)
print("B → C Transformation (move LAST element)")
print("="*60)
C = [5, 4, 3, 2, 1, 10, 9, 8, 7, 6]
ops_BC = trace_operations(B, C, 'last')
print(f"\nTotal B→C: {ops_BC} operations × 8592 = {ops_BC * 8592}")

print("\n" + "="*60)
print(f"TOTAL COST: {ops_AB * 5688} + {ops_BC * 8592} = {ops_AB * 5688 + ops_BC * 8592}")
print(f"Expected: 128520")
