import sys
import threading

def main():
    input = open('input.txt', 'r').read
    data = input().split()

    index = 0
    T = int(data[index])
    index += 1

    results = []

    for _ in range(T):
        N, K = map(int, (data[index], data[index+1]))
        index += 2

        A = list(map(int, data[index:index+N]))
        index += N
        B = list(map(int, data[index:index+N]))
        index += N
        C = list(map(int, data[index:index+N]))
        index += N
        D = list(map(int, data[index:index+N]))
        index += N

        dp_hp = [0] * (N + 2)
        dp_turns = [0] * (N + 2)

        best_hp = [0] * (N + 2)
        best_turns = [0] * (N + 2)

        lure_hp = [0] * (N + 2)
        lure_turns = [0] * (N + 2)

        for i in range(N-1, -1, -1):
            if i + K > N:
                end = N
            else:
                end = i + K

            total_hp = 0
            total_turns = 0
            for j in range(i, end):
                total_hp += A[j] + C[j]
                total_turns += D[j]

            lure_hp[i] = total_hp
            lure_turns[i] = total_turns

        for i in range(N-1, -1, -1):
            hp1 = A[i] + best_hp[i+1]
            turns1 = B[i] + best_turns[i+1]

            if i >= 1:
                hp2 = lure_hp[i] + best_hp[min(N, i+K)]
                turns2 = lure_turns[i] + best_turns[min(N, i+K)]

                if hp2 * turns1 > hp1 * turns2:
                    best_hp[i] = hp2
                    best_turns[i] = turns2
                else:
                    best_hp[i] = hp1
                    best_turns[i] = turns1
            else:
                best_hp[i] = hp1
                best_turns[i] = turns1

        final_score = best_hp[0] / best_turns[0]
        results.append(f"{final_score:.7f}")

    print('\n'.join(results))

threading.Thread(target=main).start()