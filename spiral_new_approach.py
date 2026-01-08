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

def spiralCollection(n, matrix, startRow, startCol):
    collected = []
    visited = [[False]*n for _ in range(n)]
    
    # directions: right, down, left, up
    directions = [(0,1), (1,0), (0,-1), (-1,0)]
    
    # start
    r, c = startRow, startCol
    visited[r][c] = True
    
    steps = 1
    d = 0  # direction index
    
    # helper to check valid
    def valid(x, y):
        return 0 <= x < n and 0 <= y < n and not visited[x][y]
    
    # total elements to traverse
    total = n*n
    count = 1
    
    # check first element
    val = matrix[r][c]
    if is_prime(abs(val)) or abs(val) % 3 == 0:
        collected.append(val)
    
    while count < total:
        for _ in range(2):  # expand step twice (right-down, left-up)
            for _ in range(steps):
                if count >= total:
                    break
                r += directions[d][0]
                c += directions[d][1]
                if not (0 <= r < n and 0 <= c < n):
                    continue
                if not visited[r][c]:
                    visited[r][c] = True
                    count += 1
                    val = matrix[r][c]
                    if is_prime(abs(val)) or abs(val) % 3 == 0:
                        collected.append(val)
            d = (d + 1) % 4
        steps += 1
    
    # Return sorted unique values
    return sorted(set(collected))


# ========================
# Driver Code
# ========================
if __name__ == "__main__":
    n = int(input())
    matrix = [list(map(int, input().split())) for _ in range(n)]
    startRow = int(input())
    startCol = int(input())
    
    out = spiralCollection(n, matrix, startRow, startCol)
    print(' '.join(map(str, out)))
