n, m = map(int, input().split(" "))
matrix = [[0 for i in range(m)] for j in range(n)]
# 배열 생성
for row in range(n):
    matrix[row] = list(input())

# 가장 많은 경우의 수
min = int((8*8)/2)
# 배열만큼 돌리기
for row in range(n-7):
    for col in range(m-7):
        tcount = 0
        rcount = 0
        for trow in range(8):
            for tcol in range(8):
                # 원점과 같은색이어야 하는 칸인데 다른 색일 경우
                if (trow+tcol)%2==0:
                    if matrix[row][col]!=matrix[row+trow][col+tcol]:
                        tcount += 1
                    else:
                        rcount += 1
                # 원점과 다른색이어야 하는 칸인데 같은 색일 경우
                elif (trow+tcol)%2!=0:
                    if matrix[row][col]==matrix[row+trow][col+tcol]:
                        tcount += 1
                    else:
                        rcount += 1
                # print(f"일치해야함?: {(trow+tcol)%2==0}\ntcount: {tcount}\n원점값: {matrix[row][col]}\n현재위치값: {matrix[row+trow][col+tcol]}\n 현재 위치: {row+trow}, {col+tcol}\n------")
        if tcount < min and rcount > tcount:
            min = tcount
        elif rcount < min and tcount > rcount:
            min = rcount
            


print(min)