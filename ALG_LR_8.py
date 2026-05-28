def frog_jump(n):
    if n == 1: return 1
    if n == 2: return 1
    if n == 3: return 2
    length = [0] * (n + 1)
    length[1], length[2], length[3] = 1, 1, 2
    for i in range(4, n + 1):
        length[i] = length[i-1] + length[i-2] + length[i-3]
    return length[n]


def min_path(matrix):
    m, n = len(matrix), len(matrix[0])
    S = [[0] * n for _ in range(m)]
    S[0][0] = matrix[0][0]
    for i in range(1, m):
        S[i][0] = S[i-1][0] + matrix[i][0]
    for j in range(1, n):
        S[0][j] = S[0][j-1] + matrix[0][j]
    for i in range(1, m):
        for j in range(1, n):
            S[i][j] = matrix[i][j] + min(S[i - 1][j], S[i][j - 1])
    return S[-1][-1]


def coin_change(coins, S):
    lengths = [10**7] * (S + 1)
    lengths[0] = 0
    for s in range(1, S + 1):
        for coin in coins:
            if s >= coin:
                lengths[s] = min(lengths[s], lengths[s - coin] + 1)
    if lengths[S] != 10 ** 7:
        return lengths[S]
    return -1


def length_of_range(arr):
    n = len(arr)
    lengths = [1] * n
    for i in range(n):
        for j in range(i):
            if arr[j] < arr[i]:
                lengths[i] = max(lengths[i], lengths[j] + 1)
    return max(lengths)


def backpack(W, weights, values):
    n = len(weights)
    lengths = [0] * (W + 1)
    for i in range(n):
        for c in range(W, weights[i] - 1, -1):
            lengths[c] = max(lengths[c], lengths[c - weights[i]] + values[i])
    return lengths[W]

n = 4
print(f'У лягушки есть {frog_jump(n)} различных маршрутов до камня {n}')

matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
print(f'Минимальная сумма чисел на пути - {min_path(matrix)}')

S = 11
coins = [1, 2, 5]
print(f'Минимальное количество монет для размена {S} - это {coin_change(coins, S)}')

arr = [1, 2, 1, 6, 9, 3, 4, 5, 6, 0, 2, 3]
print(f'Длина наибольшей строго возрастающей подпоследовательности - {length_of_range(arr)}')

W = 10
weights = [2, 3, 5]
values = [6, 7, 10]
print(f'Наибольшая ценность рюкзака - {backpack(W, weights, values)}')