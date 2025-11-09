MOD = 10**9 + 7

def solve():
    import sys
    sys.setrecursionlimit(1 << 25)
    
    with open('input.txt', 'r') as f:
        data = f.read().split()
    
    idx = 0
    T = int(data[idx])
    idx += 1
    
    results = []
    
    for _ in range(T):
        N = int(data[idx])
        idx += 1
        A = list(map(int, data[idx:idx+N]))
        idx += N
        
        dp = [[[0, 0] for _ in range(N)] for _ in range(N)]
        
        # Initialize base cases
        for i in range(N):
            dp[i][i][A[i]] = 1
        
        # Fill DP
        for length in range(2, N+1):
            for l in range(N - length + 1):
                r = l + length - 1
                for k in range(l, r):
                    for left in [0, 1]:
                        for right in [0, 1]:
                            cntL = dp[l][k][left]
                            cntR = dp[k+1][r][right]
                            if cntL == 0 or cntR == 0:
                                continue
                            
                            # AND
                            dp[l][r][left & right] = (dp[l][r][left & right] + cntL * cntR) % MOD
                            # OR
                            dp[l][r][left | right] = (dp[l][r][left | right] + cntL * cntR) % MOD
                            # XOR
                            dp[l][r][left ^ right] = (dp[l][r][left ^ right] + cntL * cntR) % MOD
        
        ans = 0
        for p in range(N):
            for q in range(p, N):
                for val in [0, 1]:
                    cnt = dp[p][q][val]
                    if cnt == 0:
                        continue
                    
                    # Build new array: pre + [val] + post
                    B = A[:p] + [val] + A[q+1:]
                    M = len(B)
                    
                    f = [[0, 0] for _ in range(M)]
                    f[0][B[0]] = 1
                    
                    for i in range(1, M):
                        for v in [0, 1]:
                            if f[i-1][v] == 0:
                                continue
                            # Try all gates
                            # AND
                            nv = v & B[i]
                            f[i][nv] = (f[i][nv] + f[i-1][v]) % MOD
                            # OR
                            nv = v | B[i]
                            f[i][nv] = (f[i][nv] + f[i-1][v]) % MOD
                            # XOR
                            nv = v ^ B[i]
                            f[i][nv] = (f[i][nv] + f[i-1][v]) % MOD
                    
                    total = f[M-1][1]
                    ans = (ans + cnt * total) % MOD
        
        results.append(ans)
    
    for r in results:
        print(r)

if __name__ == "__main__":

    solve()