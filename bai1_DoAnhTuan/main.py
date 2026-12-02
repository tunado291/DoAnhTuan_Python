def solve(n, k, a):
    s = sorted(a)
    l, r = 0, n - 1
    while l < r:
        t = s[l] + s[r]
        if t == k:
            x, y = s[l], s[r]
            break
        if t < k:
            l += 1
        else:
            r -= 1
    else:
        return "-1" 

    i = a.index(x)
    if x == y:
        j = a.index(y, i + 1)  
    else:
        j = a.index(y)
    return f"{i} {j}" if i < j else f"{j} {i}"


def main():
    with open("input.txt", "r") as f:
        data = f.read().split()
    n, k = int(data[0]), int(data[1])
    a = list(map(int, data[2:2 + n]))
    n = len(a)
    result = solve(n, k, a)
    with open("output.txt", "w") as f:
        f.write(result + "\n")


main()
