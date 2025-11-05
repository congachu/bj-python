count = int(input())

a = sorted(list(map(int, input().split())), reverse=True)
b = sorted(list(map(int, input().split())))

sum = 0

for i in range(count):
    sum += a[i] * b[i]

print(sum)
