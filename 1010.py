def fac(number: int)-> int:
    result = 1
    for i in range(number):
        result *= number
        number -= 1
    return result

cnt = int(input())

for i in range(cnt):
    n, m = map(int, input().split(" "))
    print(int(fac(m)/(fac(m-n)*fac(n))))