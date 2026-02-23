n = int(input())
result = 1
if 4 < n < 16:
    for i in range(1, n + 1):
        result = result * i
    print(result)
else:
    print("Wrong number")