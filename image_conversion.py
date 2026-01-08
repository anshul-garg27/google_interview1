def minimumCost(N, A, B, C, K1, K2):
    """
    Optimal mathematical solution using subsequence matching.
    Time: O(N), Space: O(1)
    
    Key insight:
    - A→B (move first): Elements at the end of A that match B's order don't need moving
    - B→C (move last): Elements at the start of B that match C's order don't need moving
    """
    
    # 1) A → B: Find longest suffix of A that is a subsequence of B
    # When moving first element, we preserve order from the end
    array_a_idx = N - 1
    array_b_idx = N - 1
    matching_suffix_length = 0
    
    while array_a_idx >= 0 and array_b_idx >= 0:
        if A[array_a_idx] == B[array_b_idx]:
            matching_suffix_length += 1
            array_a_idx -= 1
            array_b_idx -= 1
        else:
            array_b_idx -= 1
    
    operations_a_to_b = N - matching_suffix_length
    
    # 2) B → C: Find longest prefix of B that is a subsequence of C
    # When moving last element, we preserve order from the start
    array_b_prefix_idx = 0
    for element_in_c in C:
        if array_b_prefix_idx < N and element_in_c == B[array_b_prefix_idx]:
            array_b_prefix_idx += 1
    
    matching_prefix_length = array_b_prefix_idx
    operations_b_to_c = N - matching_prefix_length
    
    # Calculate total cost
    total_cost = operations_a_to_b * K1 + operations_b_to_c * K2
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
