T = int(input())
for _ in range(T):
    S = input().strip()
    ourAns = 0
    let_count_u = 0
    let_pairs_uw = 0
    for let_c in S:
        if let_c == 'u':
            ourAns += let_pairs_uw
            let_count_u += 1
        elif let_c == 'w':
            let_pairs_uw += let_count_u
    print(ourAns)