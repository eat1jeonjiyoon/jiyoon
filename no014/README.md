# 12월3일(14주차)

1. 정렬 알고리즘의 종류
    - 오름차순 정렬
    - 내림차순 정렬
        - 선택 정렬: 데이터 중 가장 작은 값을 맨 앞(현재위치)과 자리를 바꿈
        - 삽입 정렬: 두 번째 부터 앞쪽(이미 정렬된 구간)과 비교, 적절한 위치에 넣음
        - 버블 정렬: 인접한 두개를 비교해 순서가 어긋나면 변경, 큰값이 밀려나게 반복함
        - 퀵 정렬: 기준점을 잡고, 보다 작은값은 왼쪽/큰값은 오른쪽으로 -> 각 배열을 재귀적으로 정렬함

- 가우스의 식
    - 1+2+3+...+(n-1)
    ~~~
    1+2+3+4+5+6+7+8+9+10
    | | | | |_| | | |  |
    | | | |_____| | |  |
    | | |_________| |  |
    | |_____________|  |
    |__________________|
    각 끝 끼리 더하면 11이 나옴.
    더한 횟수는 5번.

    더한 값과 더한 횟수를 곱하면 값이 나옴.
    11*5 = 55
    ~~~

- 1차원 배열의 중앙값 계산
    - 평균값
    - 중앙값

---
- 선택 정렬
```python
def min_inex(arr):
    min_idx = 0
    for i in range(1, len(arr)):
        # if arr[min_idx] > arr[i]:
        if arr[i] < arr[min_idx]:
            min_idx = i
    return min_idx

test_arr = [5, 2, 9, 1, 15, 6]
foo = min_inex(test_arr)
# print(foo)
print(test_arr[foo])
```

---
- 재사용성: foo = [None for _ in range(3)] 처럼 배열에 for문을 돌릴 순 있지만, foo = [ ] 처럼 하는게 좋다.
```python
def min_inex(arr):
    min_idx = 0
    for i in range(1, len(arr)):
        # if arr[min_idx] > arr[i]:
        if arr[i] < arr[min_idx]:
            min_idx = i
    return min_idx

test_arr = [5, 2, 9, 1, 15, 6]
after = []
for _ in range(len(test_arr)):
    foo = min_inex(test_arr)
    after.append(test_arr[foo])
    del test_arr[foo]
print(after)
```

---
```python
def min_inex(arr):
    n = len(arr)
    for i in range(0, n-1):
        min_index = i
        for j in range(i+1, n):
            if arr[j] < arr[min_index]:
                min_index = j
            arr[i], arr[min_index] = arr[min_index], arr[i]
    return arr

test_arr = [5, 2, 9, 1, 15, 6]

print("test_arr:", test_arr)
foo = min_inex(test_arr)    
print(foo)
```