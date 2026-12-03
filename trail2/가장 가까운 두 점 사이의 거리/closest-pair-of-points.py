n = int(input())
points = [tuple(map(int, input().split())) for _ in range(n)]
x = [p[0] for p in points]
y = [p[1] for p in points]

# Please write your code here.
min_dist = float('inf')
for i in range(n):
    for j in range(i + 1, n):
        if i != j:
            x1, y1 = x[j], y[j]
            dist = ((x[i] - x1) ** 2) + ((y[i] - y1) ** 2)
        min_dist = min(min_dist, dist)
print(min_dist)