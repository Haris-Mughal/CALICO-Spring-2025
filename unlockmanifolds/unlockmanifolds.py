def main():
    T = int(input())
    for _ in range(T):
        N, M = map(int, input().split())
        grid = []
        pos = dict()
        
        for r in range(N):
            row = list(map(int, input().split()))
            grid.append(row)
            for c in range(M):
                pos[grid[r][c]] = (r, c)
        
        actions = 0
        cur_r, cur_c = 0, 0
        
        for num in range(1, N*M + 1):
            target_r, target_c = pos[num]
            row_moves = min(abs(cur_r - target_r), N - abs(cur_r - target_r))
            col_moves = min(abs(cur_c - target_c), M - abs(cur_c - target_c))
            actions += row_moves + col_moves
            cur_r, cur_c = target_r, target_c
        
        print(actions)

if __name__ == "__main__":
    main()
