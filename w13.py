# 39
def print_odds(n):
    for i in range(0, n+1):
        if i % 2 != 0:
            print(i, end=' ')

num = int(input())
print_odds(num)

# 40
def print_numbers(n):
    for i in range(0, n+1):
        if i % 3 == 0:
            print(i, end=' ')

num = int(input())
print_numbers(num)

# 41
def max_min(a, b, c, d):
    maxn = max(a, b, c, d)
    minn = min(a, b, c, d)
    return maxn, minn

n1, n2, n3, n4 = map(int, input().split())
mx, mn = max_min(n1, n2, n3, n4)
print(mx, mn)

# 42
def print_odds(n):
    for i in range(0, n+1):
        if i % 2 != 0:
            print(i, end=' ')

num = int(input())
print_odds(num)

# 43
def print_numbers(n):
    result = 1
    for i in range(1, n+1):
        result *= i
    return result

num = int(input())
print(print_numbers(num))

# 44
def print_numbers(a, b):
    for i in range(1, a+1):
        for j in range(1, b+1):
            if i * j >= 30:
                print(i * j)

n1, n2 = map(int, input().split())
print_numbers(n1, n2)

# 45
def print_numbers(n):
    result = 0
    for i in n:
        result += i
    print(result)

a = [1, 2, 3, 4, 5]
print_numbers(a)