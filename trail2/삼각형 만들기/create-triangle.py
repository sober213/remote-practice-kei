n = int(input())
points = [tuple(map(int, input().split())) for _ in range(n)]
x = [p[0] for p in points]
y = [p[1] for p in points]

# Please write your code here.

OFFSET = 10000
new_x = []
new_y = []
for i in range(n):
    x1 = x[i]
    y1 = y[i]
    x1 += OFFSET
    y1 += OFFSET 
    new_x.append(x1)
    new_y.append(y1)

def get_max_triangle(i1, j1, k1):
    global new_x, new_y
    widths = []
    heights = []
 
    for elem in [i1, j1, k1]:
        widths.append(new_x[elem])
        heights.append(new_y[elem])
    if len(set(widths)) != 2 or len(set(heights)) != 2:
        return 0
    t_width = max(widths) - min(widths)
    t_height = max(heights) - min(heights)
    t_area = t_width * t_height
    return t_area

max_area = 0
for i in range(n):
    for j in range(n):
        for k in range(n):
            if i != j and i != k and j != k:
                area = get_max_triangle(i, j, k)
                max_area = max(max_area, area)
if max_area == 0:
    print(0)
else:
    print(max_area)