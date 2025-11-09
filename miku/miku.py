T = int(input())
for _ in range(T):
    S = input()
    positions_of_u = []
    for let_idx, let_c in enumerate(S):
        if let_c == 'u':
            positions_of_u.append(let_idx)

    ourAns = 0
    let_n = len(positions_of_u)

    for let_i in range(let_n):
        for let_j in range(let_i + 1, let_n):
            for let_k in range(positions_of_u[let_i] + 1, positions_of_u[let_j]):
                if S[let_k] == 'w':
                    ourAns += 1
                    break
    print(ourAns)
