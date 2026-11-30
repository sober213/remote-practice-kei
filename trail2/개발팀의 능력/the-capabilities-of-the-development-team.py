arr = list(map(int, input().split()))

# Please write your code here.

# 두 팀원을 정했을 때 함수 하나로 끝난 경우는 
# 비교값이 능력합에서 뺀 값 하나로 정해질 때
# 여기서는 비교값이 안 된다 
# 모든 팀의 능력치가 서로 달라야 한다는 조건
# 두개 뽑아서 합이 나머지보다 크거나 같으면 최대능력팀 
# 나머지팀에서 두 명 뽑아서 더 작은팀이 최소능력팀
# 최대능력팀 최소능력팀 차 반환하는 함수
# 반복문 내 반환값과 최솟값 비교, 갱신

def get_diff(x1, x2):
    team_1 = arr[x1] + arr[x2]
    min_diff = sum(arr)
    for i, elem in enumerate(arr):
        if i != x1 and i != x2:
            team_2 = sum(arr) - team_1 - elem
            teams = [elem, team_1, team_2]
            if elem != team_1 and elem != team_2 and team_1 != team_2:
                diff = max(teams) - min(teams)
                min_diff = min(min_diff, diff)
    return min_diff

min_diff_r = sum(arr)
for i in range(5):
    for j in range(5):
        if i != j:
            diff = get_diff(i, j)
            min_diff_r = min(min_diff_r, diff)
if min_diff_r == sum(arr):
    print(-1)
else:
    print(min_diff_r)
