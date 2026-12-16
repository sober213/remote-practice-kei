X, Y = map(int, input().split())

# Please write your code here.

max_sum = 0
for i in range(X, Y + 1):
    t_tuple = tuple(map(int, list(str(i))))
    max_sum = max(max_sum, sum(t_tuple))
print(max_sum)