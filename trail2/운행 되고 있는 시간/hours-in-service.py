n = int(input())
times = [tuple(map(int, input().split())) for _ in range(n)]
a = [t[0] for t in times]
b = [t[1] for t in times]

# Please write your code here.

max_work = 0
for i in range(n):
    t_work = [0 for _ in range(1000)]
    for j in range(n):
        if i != j:
            x1, x2 = a[j], b[j]
            for k in range(x1, x2):
                t_work[k] += 1
    cnt = 0
    for elem in t_work:
        if elem > 0:
            cnt += 1
    max_work = max(max_work, cnt)
print(max_work)