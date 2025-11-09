import collections

def main():
    with open('input.txt', 'r') as f:
        data = f.read().split()
    
    idx = 0
    T = int(data[idx])
    idx += 1

    for _ in range(T):
        N = int(data[idx])
        M = int(data[idx+1])
        idx += 2
        S = data[idx]
        idx += 1
        grid = []
        pos = dict()
        for i in range(N):
            row = list(map(int, data[idx:idx+M]))
            idx += M
            grid.append(row)
            for j, num in enumerate(row):
                pos[num] = (i, j)
        
        drift_length = len(S)
        drift_map = {'U': (-1, 0), 'D': (1, 0), 'L': (0, -1), 'R': (0, 1)}
        move_dirs = [(0,0), (0,1), (0,-1), (1,0), (-1,0)]  # do nothing, right, left, down, up
        
        # Now add target_number in BFS state
        cur_r, cur_c = pos[1]
        target_number = 2
        time = 0
        moves = 0

        queue = collections.deque()
        visited = set()
        queue.append((cur_r, cur_c, time % drift_length, 1))  # (r, c, drift_idx, current_number)
        visited.add((cur_r, cur_c, time % drift_length, 1))

        while queue:
            size = len(queue)
            for _ in range(size):
                r, c, drift_idx, current_number = queue.popleft()

                if current_number == N*M+1:
                    print(moves)
                    queue.clear()
                    break

                for dr, dc in move_dirs:
                    nr = (r + dr) % N
                    nc = (c + dc) % M
                    ddr, ddc = drift_map[S[drift_idx]]
                    nr = (nr + ddr) % N
                    nc = (nc + ddc) % M
                    next_drift_idx = (drift_idx + 1) % drift_length

                    next_number = current_number
                    if grid[nr][nc] == current_number:
                        next_number += 1

                    state = (nr, nc, next_drift_idx, next_number)
                    if state not in visited:
                        visited.add(state)
                        queue.append(state)
            moves += 1


if __name__ == "__main__":
    main()