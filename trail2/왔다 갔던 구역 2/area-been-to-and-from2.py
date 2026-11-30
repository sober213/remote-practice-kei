n = int(input())
x = []
dir = []
for _ in range(n):
    xi, di = input().split()
    x.append(int(xi))
    dir.append(di)

# Please write your code here.
arr = [0 for _ in range(2000)]
OFFSET = 1000
dir_num = 0
segments = [] 
dxs = [-1, 1]
x1 = 0
for i in range(n):
    if dir[i] == 'L':
        section_left = x1 - x[i]
        section_right = x1
        x1 -= x[i]
    else:
        section_left = x1
        section_right = x1 + x[i]
        x1 += x[i]
    segments.append([section_left, section_right])

for x1, x2 in segments:
    x1, x2 = x1 + OFFSET, x2 + OFFSET
    for i in range(x1, x2):
        arr[i] += 1

cnt = 0
for elem in arr:
    if elem >= 2:
        cnt += 1
print(cnt)