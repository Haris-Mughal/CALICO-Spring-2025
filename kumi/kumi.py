def solve():

    with open('input.txt', 'r') as file:

        lines = file.read().split()

    

    T = int(lines[0])

    Ns = list(map(int, lines[1:]))



    for N in Ns:

        res = []

        while N >= 2:

            res.append('uw')

            N -= 1

        res.append('u')

        print(''.join(res))

if __name__ == "__main__":

    solve()