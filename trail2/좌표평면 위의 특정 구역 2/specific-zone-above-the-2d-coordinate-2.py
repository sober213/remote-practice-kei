n = int(input())
points = [tuple(map(int, input().split())) for _ in range(n)]
x = [p[0] for p in points]
y = [p[1] for p in points]

# Please write your code here.

# 잘 모르는 상태로 삽질해서 푸는 게 석박사급 문제 아니면 자랑할 일 아니다
# 그냥 잘 모르겠음 => 나가
# 아 풀릴거같은데 => 나가 

# 점 하나씩 빼면서 점 중 최대x - 최소x * 최대y - 최소y 해서 그 중 최소
# 현재 할 수 있는 거 n 순회하면서 i빼놓고 나머지 j 순회반복 j인덱스 x에 넣으면
# 반복당 x 값 하나씩 튀어나옴 y에 넣어도 마찬가지 그 중 최댓값에서 최솟값 빼기
min_sqr = float('inf')
for i in range(n):
    results_x = []
    results_y = []
    for j in range(n):
        if i == j:
            continue
        results_x.append(x[j])
        results_y.append(y[j])
    t_x = max(results_x) - min(results_x)
    t_y = max(results_y) - min(results_y)
    t_sqr = t_x * t_y
    min_sqr = min(min_sqr, t_sqr)
print(min_sqr)