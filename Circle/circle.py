from decimal import Decimal, getcontext

getcontext().prec = 50

def find_area(points):
    xs = [x for x, y in points]
    ys = [y for x, y in points]
    width = max(xs) - min(xs)
    height = max(ys) - min(ys)
    return width * height

def main():
    T = int(input())
    for _ in range(T):
        N = int(input())
        points = []
        for _ in range(N):
            x, y = map(Decimal, input().split())
            points.append((x, y))
        area = find_area(points)
        print(area)

if __name__ == "__main__":
    main()
