# 전지윤
## 202630129
-------------------------------------------------------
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

----
----
----
-------------------------------------------------------
# 11월26일(13주차)

1. 재귀호출(Recursion): (다시 귀환)본인을 호출함
    - 콜백함수
    - 재귀 호출(함수)의 형태
2. 재귀 알고리즘: 양쪽에 거울이 서로 마주보니 거울 속에서 비침이 무한반복됨
    - 예) 마트료시카 인형
        - 동일한 작동을 무한적으로 반복함
---

- vs코드에서 막고 있어서 무한 반복(루프)을 볼 수 없다.
    - 무한 반복하면 종료 불가 리소스를 많이 잡아먹음 -> 오류
```python
def callback():
    print("Callback function executed")
    callback()

callback()
```

---
- 함수의 무한 루프를 종료시킬 수 있어야 한다.
```python
def callback():
    global count
    count -= 1
    if count == 0:
        print("Count reached zero. Stopping execution.")
        return
    print("Callback function executed")
    callback()

count = 10
callback()
```

---
- 매개변수 필수
```python
def callback(num):
    # global count
    num -= 1
    if num == 0:
        print("Count reached zero. Stopping execution.")
        return
    print("Callback function executed. count", num)
    callback(num)

callback(10)
```

---
- 1에서 10까지 더하기
```python
def add_numbers(num):
    if num <= 1:
        return 1
    else:
        return num + add_numbers(num - 1)

    print(add_numbers(900))
```

---
```python
def add_numbers(start, end):
    foo = start + end
    bar = foo + end
    woo = bar / 2
    print("woo:", woo)

add_numbers(1, 10)
```

---
- 연산 횟수를 줄임(좋은 알고리즘)
```python
def add_numbers(start, end):
    foo = ((start + end) * end) / 2
    print("foo:", foo)

add_numbers(1, 100000)
```

---
- 1을 호출하기 위해 // print("n:", n) // 사용
```python
def factorial(n):
    if n <= 1:
        print("n:", n)
        return 1
    print("n:", n)
    foo = factorial(n - 1)
    print("n:", n)
    return n * foo

print(factorial(5))
```

---
- 로켓 카운트다운
```python
# def countdown(n):
#     if n <= 0:
#         print("발사!!!")
#         return
#     print(n)
#     countdown(n - 1)

# countdown(5)

def countdown(n):
    for i in range(n, 0, -1):
        print(i)
    print("발사!!!")

countdown(5)
```

---
- ( * )을 이용해 삼각형 출력
```python
def print_start(n):
    if n <= 0:
        return
    print("*" * n) #역삼각형
    print_start(n - 1)
    print("*" * n) #삼각형

print_start(5)
```

---
- 각 단은 1부터 시작하니까 1은 상수임
```python
# def gugu(dan, num):
#     num = 1
#     if num > 9:
#         return
#     print(f"{dan} * {num} = {dan * num}")
#     gugu(dan, num + 1)

# gugu(2)

def multiplication_table():
    for i in range(1, 10):
        for j in range(1, 10):
            print(f"{i} x {j} = {i * j:2}")
        print()

multiplication_table()
```

---
- 피보나치 수열: 첫째 항과 두번째 항이 1임
    - 수열: 어떤 공식을 더한(1,2,3,4,5... 또한 수열임)
~~~
_____________________________________
|       |   2   |                   |
|   3   |_______|                   |
|_______|_1_|_1_|                   |
|               |                   |
|               |           8       |
|       5       |                   |
|               |                   |
|_______________|___________________|
1, 1, 2, 3, 5, 8, 13, 21
~~~
- 회문: 앞으로 읽으나 뒤로 읽으나 똑같음
    - 예) 우영우, 기러기, 스위스, 토마토, level, Borrw or rob(borr)
- 프랙탈(Fractal): 작은 부분이 전체와 비슷한 모양으로 끊임없이 반복되는 기하학적 구조

----
----
----
-------------------------------------------------------
# 11월19일(12주차)

1. 정점 = 노드
2. 간선,엣지 = 연결
---

- 그래프 구조
    - 방향 그래프: 간선에 방향(화살표)이 있는 그래프
    - 무방향 그래프: 간선에 방향(화살표)이 없는 그래프
    - 가중치 그래프: 간선 마다 가중치가 다르게 부여됨
    - 최소 신장 트리: 최소 간선으로 그래프의 모든 정점이 연결됨
    - 깊이 우선 탐색의 작동: 그래프의 모든 정점을 한 번씩 방문함(Graph Traversal)

- 그래프의 인접 행렬 표현: 자기 자신을 가리키는 엣지가 없으면 0.
    - 정점 그래프의 인접 행렬 초기 상태
~~~
        [A]                     _________________
                                | 0 |   |   |   |
[B]             [C]     ->      |   | 0 |   |   |
                                |   |   | 0 |   |
        [D]                     |   |   |   | 0 |
                                -----------------
~~~

---
- 그래프 정점 생성
```python
class graph():
    def __init__(self,size):
        self.SIZE = size
        self.graph = [[0 for _ in range(size)] for _ in range(size)]

G1 = graph(4)
```

---
- 함수 선언 부분
```python
class graph():
    def __init__(self,size):
        self.SIZE = size
        self.graph = [[0 for _ in range(size)] for _ in range(size)]

def print_graph(name, g):
    print("=== " + name + " 그래프 정보 출력 ===")
    for row in range(g.SIZE):
        for col in range(g.SIZE):
            print(g.graph[row][col], end="")
        print()
```
- 전역 변수 선언 부분
```python
G1, G3 = None, None
```
- 함수 호출(없으면 오류남)
```python
G1 = graph(4)
```
- //G1.graph[초코][딸기] = 1// 처럼 한글로 작성하면 오류날 가능성 높음
```python
G1.graph[0][1] = 1
G1.graph[0][2] = 1
G1.graph[0][3] = 1
G1.graph[1][0] = 1
G1.graph[1][2] = 1
G1.graph[2][0] = 1
G1.graph[2][1] = 1
G1.graph[2][3] = 1
G1.graph[3][0] = 1
G1.graph[3][2] = 1
print_graph("G1", G1)
# print("=== G1 무방향 그래프 ===")
# for row in range(G1.SIZE):
#    for col in range(G1.SIZE):
#        print(G1.graph[row][col], end="")
#    print()
```
```python
G3 = graph(4)
G3.graph[0][1] = 1
G3.graph[0][2] = 1
G3.graph[3][0] = 1
G3.graph[3][2] = 1
print_graph("G3", G3)
# print("=== G3 무방향 그래프 ===")
# for row in range(G3.SIZE):
#     for col in range(G3.SIZE):
#         print(G3.graph[row][col], end="")
#     print()
```

----
----
----
-------------------------------------------------------
# 11월12일(11주차)

- README통합
    - README를 한 README에 모아서 작성함
        - 예) 사용 설명서

---
- Queue 
    - front
    - rear
        - front = rear : 큐의 값이 비어있다
- 원형큐
    - (rear +1) -> 데이터 삽입
    - 하나 비어있다 : 꽉찬 상태
        - 예) (4 +1) % 5 -> 5 % 5 = 0 ##front와 같은 값이면 빈 값임.
        - 예) (1 +1) % 5 -> 2 % 5 = 2 ##front와 다른 값
```python
if((rear값 +1) % n == front값):
```

- 이진 트리(비선형 자료구조) : 나무가 꺼꾸로됨
~~~
_________________
      ↖ ↗
        |
        |
      ↙|↘
    ↙| | |
    ↙  ↘ ↘
        ↙| |
        | ↘
      ↙
~~~

---
```python
class tree_node:
    def __init__(self):
        self.left = None
        self.data = None
        self.right = None

node1 = tree_node()
node1.data = "커피"

node2 = tree_node()
node2.data = "우유"
node1.left = node2

node3 = tree_node()
node3.data = "주스"
node1.right = node3

node4 = tree_node()
node4.data = "물"
node2.left = node4

node5 = tree_node()
node5.data = "콜라"
node2.right = node5

node6 = tree_node()
node6.data = "사이다"
node3.left = node6

print("=== 이진 트리 구조 ===")
print(node1.data, end="") # 공란없이(end="")
print()
print(node1.left.data, node1.right.data, end="")
print()
print(node1.left.left.data, node1.left.right.data, node1.right.left.data)
```

----
----
----
-------------------------------------------------------
# 11월5일(10주차)

- Stack, Queue</li>
- Stack:
    1. push
    2. pop
- Queue:
    1. EnQueue
    2. DeQueue

```python
# Queue 초기화 함수
def init_queue(size):
    global print_q, front, rear
    print_q = [None] * size
    # front=rear=-1 이렇게 하면 안됨
    front = -1
    rear = -1
    return print("큐 초기화 완료! 큐의 크기: " + str(size))

def enqueue(data):
    global rear
    if if_queue_full():
        return print("큐가 가득 찼습니다!")
    else:
        rear += 1
        print_q[rear] = data
        return print("현재 rear: " + str(rear))

def dequeue():
    global front
    if if_queue_empty():
        return print("큐가 비어있습니다! 삭제할 데이터가 없습니다.")
    front += 1
    temp = print_q[front]
    print_q[front] = None
    return temp

def peek():
    global front
    if if_queue_empty():
        return print("큐가 비어있습니다! peek 불가!")
    else:
        temp = print_q[front + 1]
        return temp

def if_queue_empty():
    global front, rear
    if front == rear:
        return True
    else:
        return False

def if_queue_full():
    global rear
    if rear == len(print_q) - 1:
        return True
    else:
        return False

def print_queue():
    print("=== 큐 상태 ===")
    print("큐의 크기: " + str(len(print_q)))
    for i in range(len(print_q)):
        print(print_q[i])
    print("현재 front: " + str(front))
    print("현재 rear: " + str(rear))
    print("==============")

init_queue(5)
enqueue("커피")
enqueue("우유")
enqueue("주스")
enqueue("물")
enqueue("콜라")
print("=== 함수 호출 전 ===")
print(peek())
print("=== 함수 호출 후 ===")
print_queue()
```

----
----
----
-------------------------------------------------------
# 10월29일(9주차)

- | FILO(선입후출) |
    - 스택(Stack): 한쪽 끝이 막혀 입구가 즉 출구라서 push(삽입)/pop(추출)/top(가장 위의 데이터(초기값: -1))
        - 예) 콘 아이스크림(콘과자 밑부분 초콜릿을 먹으려면 딸기->바닐라->커피 차례대로 먹어야됨/물론, 방법은 사람마다 다르겠지만 예를 들자면 그렇다.)
~~~
  (push)    딸기       ↑
    |       바닐라     |
    |       커피       |
    |       초콜릿     |
    ↓                (pop)
~~~

- | FIFO(선입선출) |
    - 큐(Queue): emgueue(넣기)/degueue(빼기)
        - 예) 입구> 4(딸기)->3(바닐라)->2(커피)->1(초코) >출구

```python
init_stack()
push()
pop()
is_stack_full()
is_stack_empty()
peek()
```

- 컴베이션
    - snake_case: 함수이름, 파일이름 등 전부 소문자 사용
    - kebab-case: snake_case와 같이 소문자를 사용하지만 다른점: -(마이너스)사용
    - PascalCase: 첫단어엔 대문자 사용
    - camelCase:  첫단어엔 소문자, 이후엔 대문자

---
프린터버퍼

- 웹브라우저: 파싱/파서(문서를 사람이 볼 수 있게 변화) | (stack) URL 히스토리 기능
- 인터프리터: 스크립트 컴파일

- API
---

```python
import webbrowser
webbrowser.open("https://www.hanbit.co.kr")
```

---
- 1
```python
# Stack의 초기화
# index  0     1     2     3     4
stack = [None, None, None, None, None]
top = -1

# 스택 상태 출력(프린트 함수)
def print_stack():
    print("=== 스택 상태 ===")
# range(start,end,step): start 부터 end까지 step만큼 증가/감소
# for i in range(top, -1, -1):
    for i in range(len(stack) - 1, -1, -1): #len(stack)에서 -1을 한 이유는 index가 4까지라
        print(stack[i])
    print("================")

# Stack 초기화 함수
def init_stack(size):
    global stack, top
    stack = [None] * size
    top = -1
    return print("스택 초기화 완료! 스택의 크기: " + str(size))

# Push 함수
def push(data):
    global top
    top += 1
    stack[top] = data
    return print("현재 top: " + str(top))

def pop():
    global top
    data = stack[top]
    stack[top] = None
    top -= 1
    return print("Pop된 데이터: " + str(data) + ", 현재 top: " + str(top))


# Stack 초기화
init_stack(7)

print_stack()

# Push
push("커피")
push("녹차")
push("꿀물")
push("레몬차")
## -1 + 1 = top /데이터를 먼저 저장해야 pop에서 데이터를 안 잃어버림(?)
#top += 1
#stack[top] = "커피" #현재 top은 0임. index 0을 찾아가
#top += 1
#stack[top] = "녹차" #현재 top은 1임. index 1을 찾아가
#top += 1
#stack[top] = "꿀물" #현재 top은 2임. index 2을 찾아가

print_stack()
#print("=== 스택 상태 ===")
## range(start,end,step): start 부터 end까지 step만큼 증가/감소
## for i in range(top, -1, -1):
#for i in range(len(stack) - 1, -1, -1): 
#    print(stack[i])

# Pop
pop()
#data = stack[top] #데이터 저장
#stack[top] = None #None으로 초기화
#top -= 1
#print(f"Pop된 데이터: " + str(data))

print_stack()
# print("=== 스택 상태 ===")
## range(start,end,step): start 부터 end까지 step만큼 증가/감소
## for i in range(top, -1, -1):
# for i in range(len(stack) - 1, -1, -1): #len(stack)에서 -1을 한 이유는 index가 4까지라
#    print(stack[i])
```
---
- 2
```python
# Stack의 초기화
# index  0     1     2     3     4
stack = [None, None, None, None, None]
top = -1

# Stack 초기화 함수
def init_stack(size):
    global stack, top
    stack = [None] * size
    top = -1
    return print("스택 초기화 완료! 스택의 크기: " + str(size))

# Push 함수
def push(data):
    global top
    if is_stack_full():
        return print("스택이 가득 찼습니다!")
    else:
        top += 1
        stack[top] = data
        return print("현재 top: " + str(top))

# Pop 함수
def pop():
    global top
    data = stack[top]
    stack[top] = None
    top -= 1
    return print("Pop된 데이터: " + str(data) + ", 현재 top: " + str(top))

# Stack Full Check
def is_stack_full():
    global top
    if top == len(stack) - 1:
        return True
    else:
        return False

# 스택 상태 출력(프린트 함수)
def print_stack():
    print("=== 스택 상태 ===")
# range(start,end,step): start 부터 end까지 step만큼 증가/감소
# for i in range(top, -1, -1):
    for i in range(len(stack) - 1, -1, -1): #len(stack)에서 -1을 한 이유는 index가 4까지라
        print(stack[i])
    print("================")

# Stack 초기화
init_stack(7)

print_stack()

# Push
push("커피")
push("녹차")
push("꿀물")
push("레몬차")
push("오렌지주스")
push("밀크티")
push("아이스티")

push("콜라")

print_stack()

# Pop
pop()

print_stack()
```
---
- 3
```python
# Stack의 초기화
# index  0     1     2     3     4
stack = [None, None, None, None, None]
top = -1

# Stack 초기화 함수
def init_stack(size):
    global stack, top
    stack = [None] * size
    top = -1
    return print("스택 초기화 완료! 스택의 크기: " + str(size))

# Push 함수
def push(data):
    global top
    if is_stack_full():
        return print("스택이 가득 찼습니다!")
    else:
        top += 1
        stack[top] = data
        return print("현재 top: " + str(top))

# Pop 함수
def pop():
    global top
    if is_stack_empty():
        return print("스택이 가득 찼습니다!")
    else:
        data = stack[top]
        stack[top] = None
        top -= 1
        return print("Pop된 데이터: " + str(data) + ", 현재 top: " + str(top))

# peek 함수
def peek():
    global top
    if is_stack_empty():
        return print("스택이 비어있습니다! peek불가!")
    else:
        return print("?")

# Stack Full Check
def is_stack_full():
    global top
    if top == len(stack) - 1:
        return True
    else:
        return False

# Stack Empty Check
def is_stack_empty():
    global top
    if top == -1:
        return True
    else:
        return False

# 스택 상태 출력(프린트 함수)
def print_stack():
    print("=== 스택 상태 ===")
# range(start,end,step): start 부터 end까지 step만큼 증가/감소
# for i in range(top, -1, -1):
    for i in range(len(stack) - 1, -1, -1): #len(stack)에서 -1을 한 이유는 index가 4까지라
        print(stack[i])
    print("================")

# Stack 초기화
init_stack(7)

print_stack()

# Push
push("커피")
push("녹차")
push("꿀물")
push("레몬차")
push("오렌지주스")
push("밀크티")
push("아이스티")

push("콜라")

print_stack()

peek() # 아이스티

# Pop
pop()
pop()
pop()
pop()
pop()
pop()
pop()

pop()

peek() # 스택이 비어있습니다!

print_stack()
```

----
----
----
-------------------------------------------------------
# 10월22일(8주차)

중간고사

----
----
----
-------------------------------------------------------
# 10월15일(7주차)

<ol>
    <li>Pre / Head / Current</li>
        <ul>
            <ul>
                <li>단순연결리스트와 원형연결리스트 모두에 존재함</li>
            </ul>
            <li><h3 style="display: inline">Pre: </h3>Head의 이전 Node임.</li>
            <li><h3 style="display: inline">Head: </h3>첫번째 Node</li>
        </ul>
    <li>단순연결리스트</li>
        <ul>
            <li>첫번째 Node의 Link는 다음 Node가 없을 때, None이 들어감.</li>
            <li>마지막 Node의 Link가 없음(<a><s>Null</s></a>None)</li>
        </ul>
    <li>원형연결리스트</li>
        <ul>
            <li>첫번째 Node의 Link는 다음 Node가 없을 때, 첫번째,
            <br>즉, 본인을 가리키는 주소가 들어감.</li>
            <li>마지막 Node의 Link가 첫번째임.</li>
            <li>링크가 비어있으면 안됨.</li>
        <ul>
</ol>
<h2>원형연결리스트</h2>

~~~
예시) 다현--> 정연--> 쯔위--> 사나--> 지효-->
                |
               재남
~~~
<ol>
    <li>재남 Node의 Link에 정연 Node의 Link를 복사/붙여넣기.</li>
    <li>정연 Node와 재남 Node의 Link가 쯔위 Node를 가리키게 됨.</li>
    <li>정연 Node의 Link에 재남 Node를 연결함.</li>
</ol>
    <h3 style="display: inline">결과: </h3>정연 Node의 Link는 재남 Node를 가리키고, <br>재남 Node의 Link는 쯔위 Node를 가리키게 됨.

~~~
예시) 다현--> 정연--> 재남--> 쯔위--> 사나--> 지효-->
~~~

----
----
----
-------------------------------------------------------
# 10월8일(6주차)

1. #### 코딩글꼴(D2Coding)
    - 파이프(|), I, l, 1 / o, O, 0 / 언더바(_) 연속으로 사용하면 몇개인지 구분이 어려움.
    - 얼라인(맞춤)이 중요함(폭이 똑같다)

2. #### Node
    - head(첫번째)노드

        ▽(같이 붙어다님)
        - pre노드(current앞)
        - current노드(타겟(현재 처리중인 노드))
    - 과정(while(?))
        - head노드 생성 및 데이터 입력
        -> pre노드로 head노드를 참조
        -> 빈노드 생성(생성하며 메모리에 할당됨)
        -> 빈노드의 링크 연결
    ▶ Memory Leak: 기존 노드들과의 연결이 끊어짐(뒤쪽 데이터들을 잃어버림)(가비지)


~~~
pre = current
pre = link
~~~

### Node ▶ | data |[link]|
___
~~~
| current |[link]|-> | head |[link]|-> | C |[link]|-> | D |[link]|-> | E |[link]|
~~~

3. #### 원형 연결 리스트
    - 장점(?): 오버헤드 발생(X)
    - 단점: current 순서대로 찾음(삭제)
---

```python
#Node 클래스 정의
class Node:
    def __init__(self): #(self, data)으로 사용하면, 입력하는 것(?)이 데이터라는 것을 알림.
        self.data = None
        self.link = None
        # 메모리 안에 있는 주소는 우리가 알수는 없으니, link

def print_nodes(start):
    current = start
    if current == None: # is None도 가능함.
        return
    print(current.data, end=' ')
    while current.link != None: # is not None > != None
        current = current.link
        print(current.data, end=' ')
    print() # <- current.data

def insertNode(findData, insertData):
    global memory, head, current, pre
    current = head
    if current.data == findData:
        node = Node()
        node.data = insertData
        node.link = head
        head = node
        return
    current = head
    while current.link != None:
        pre = current
        current = current.link
        if current.data == findData:
            node = Node()
            node.data = insertData
            node.link = current
            pre.link = node
            return

    node = Node()
    node.data = insertData
    current.link = node

# 전역 변수 선언
memory = [] #노드 저장(23번에 생성된 노드)
head, current, pre = None, None, None
dataArray = ["다현", "정연", "쯔위", "사나", "지효"]

if __name__ == "__main__":
    node = Node() #노드 생성
    node.data = dataArray[0] #첫 번째 노드에 데이터 저장
    head = node #head가 첫 번째 노드를 가리킴
    memory.append(node) #메모리에 노드 저장

    for data in dataArray[1:]: #두 번째 이후 노드
        pre = node #이전 노드 지정(?)
        node = Node() #새로운 노드 생성
        node.data = data #데이터 저장
        pre.link = node #이전 노드의 링크를 새 노드로 연결
        memory.append(node) #메모리에 노드 저장

    print_nodes(head) #연결리스트 출력

    insertNode("다현", "화사") #첫 번째 노드 앞에 삽입
    print_nodes(head) #연결리스트 출력
    insertNode("사나", "솔라") #중간 노드 앞에 삽입
    print_nodes(head) #연결리스트 출력
    insertNode("재남", "문별") #마지막 노드 뒤에 삽입
    print_nodes(head) #연결리스트 출력
```

----
----
----
-------------------------------------------------------
# 10월1일(5주차)


1. 선형 리스트
    - 단점: 시간복잡도(늘어날수록 그만큼 시간이 기하급수적으로 늘어남/삽입,삭제를 할 때)
2. 단순 연결 리스트
    - Node: data와 link가 연결된 것
    - link(주소)(None이 없으면 마지막 데이터(?))
    - append
    - 가비지 / 가비지 컬렉션
    - 디스크 조각모음
    - current노드는 첫번째 노드를 가리킴(?)

---
```python
class Node:
    def __init__(self): #(self, data)으로 사용하면, 입력하는 것(?)이 데이터라는 것을 알림.
        self.data = None
        self.link = None

# 노드 생성. 첫 번째 노드라서 link는 None으로 설정.
node1 = Node() #node1 = Node("다현")으로도 사용 가능함.
node1.data = "다현"

node2 = Node()
node2.data = "정연"
node1.link = node2

node3 = Node()
node3.data = "쯔위"
node2.link = node3

node4 = Node()
node4.data = "사나"
node3.link = node4

node5 = Node()
node5.data = "지효"
node4.link = node5
#node5는 마지막 노드라서 link없다(?)

print(node1.data, end=', ')
print(node1.link.data, end=', ')
print(node1.link.link.data, end=', ')
print(node1.link.link.link.data, end=', ')
print(node1.link.link.link.link.data, end=' ')
#node1.다음으로 적혀진 link가 node2의 데이터 이고, 다음 link가 node3의 데이터임.
#그래서, node1.link(node2).link(node3).link(node4).link(node5)인 것.
#근데 이렇게 쓰면 노드가 많아질때 복잡해짐.

#24시간 돌림(?): for문 / 언제 끝날지 모르는, 입력받을 때 까지 기다림: while문
print("\n\n연결리스트 출력")
current = node1
print(current.data, end=', ')
while current.link is not None: # is not None을 != None로도 사용 가능함.
    current = current.link
    print(current.data, end=', ')
print(current.data)

####

new_node = Node()
new_node.data = "재남"
new_node.link = node3
node2.link = new_node

print("\n\n연결리스트 출력")
current = node1
print(current.data, end=', ')
while current.link is not None: # is not None을 != None로도 사용 가능함.
    current = current.link
    print(current.data, end=', ')

node2.link = node3
del(new_node) #python은 객체 자체를 메모리에서 지워주진 않음(?)
print("\n\n연결리스트 출력")
current = node1
print(current.data, end=', ')
while current.link is not None: # is not None을 != None로도 사용 가능함.
    current = current.link
    print(current.data, end=', ')
```

---
```python
#kakao = []
#kakao_len = len(kakao)
#kakao.append("다현")
#print(kakao)
#kakao_len = len(kakao)
#print(kakao_len)
#kakao[kakao_len -1] = "정연"
#print(kakao)
#kakao[1] = "쯔위" #이건 오류 테스트한거

kakao = []
kakao_len = len(kakao)
kakao.append("다현")
kakao.append("정연")
kakao.append("쯔위")
kakao.append("사나")
kakao.append("지효")

for i in range(len(kakao)):
    print(kakao[i], end=', ')

print
```

----
----
----
-------------------------------------------------------
# 9월24일(4주차)

추석

----
----
----
-------------------------------------------------------
# 9월17일(3주차)

 1. 선형 자료구조
 2. 비선형 자료구조
 3. 파일 자료구조:
    ▶ 순차 파일
    ▶ 직접 파일
    ▶ 색인 파일

4. 알고리즘 표현 방법
5. 설치 확인 방법(버전):
    ▶ --version
    ▶ -v
    ▶ 간혹 있는 경우( --v / -version )

---
```python
#하나씩 밀어서? 오버라이트?
#kakao = ["가나", "다라", "마바", "사아", "자차"]
#print(kakao)
#print(kakao[0])
#print(kakao[4])
#kakao.append(None)
#print(kakao)
#kakao[5] = "카타"
#print(kakao)

#kakao = ["가나", "다라", "마바", "사아", "자차"]
#print(kakao)
#kakao.append(None)
#print(kakao)
#kakao[5] = kakao[4]
#kakao[4] = None
#print(kakao)
#kakao[4] = kakao[3]
#kakao[3] = None
#print(kakao)
#kakao[3] = "삽입"
#print(kakao)

kakao = ["가나", "다라", "마바", "사아", "자차"]
print(kakao)
kakao.append(None)
print(kakao)
kakao[5] = kakao[4]
kakao[4] = None
print(kakao)
kakao[4] = kakao[3]
kakao[3] = None
print(kakao)
kakao[3] = "삽입"
print(kakao)
kakao[3] = None
print(kakao)
kakao[3] = kakao[4]
kakao[4] = None
print(kakao)
kakao[4] = kakao[5]
kakao[5] = None
print(kakao)
```

---
```python
kakao = ["가나", "다라", "마바", "사아", "자차"]
temp = kakao[4]
print(kakao)
kakao.append("삽입")
print(kakao)
kakao[4] = kakao[5]
kakao[5] = temp
temp = kakao[3]
print(kakao)
kakao[3] = kakao[4]
kakao[4] = temp
print(kakao)
```

----
----
----
-------------------------------------------------------
# 9월10일(2주차)

### 마크다운 문법
# h1 태그
## h2 태그
### h3 태그
...
###### h6 태그

~~~
*이텔릭체*

**볼드체**

***이텔릭+볼드***

~~취소선~~
~~~
밑줄
---
***

1. 감자
2. 옥수수
3. 배추


* 감자
* 옥수수
* 배추
    * 배추 김치
        * 신김치
            * 여기서 부터는 같음.

### 코드 블럭
```java
public class HelloWorld {
    public static void main(String[] args) {
        // 화면에 문장을 출력합니다
        System.out.println("Hello, Java!");
        
        int age = 20;
        String name = "홍길동";
        
        System.out.println(name + "의 나이는 " + age + "살입니다.");
    }
}
```

```py
# 화면에 문장을 출력합니다
print("Hello, Python!")

# 변수 선언 (데이터 타입을 자동으로 지정합니다)
age = 20
name = "홍길동"

# 문자열 포맷팅을 사용한 출력
print(f"{name}의 나이는 {age}살입니다.")
```

복사는 `ctrl+c` 입니다.

### 링크
(괄호 안에 주소 작성, "호거함.")
[구글 바로가기](https://google.com "구글 사이트")

(괄호 안에 #을 하면 ?전에 한거 나옴?)
[코드 블럭](#코드-블럭 "코드블럭 예제")

느낌표는 외부 링크가 아닐때(?)[이건 로딩중일때 표시할 이름?]
괄호 주소에 상위.. 을 하면 이미지가 취소?된 것 처럼 보임

![깃 로고](./image.png "git logo")

![깃 로고](../image.png "git logo")

----
----
----
-------------------------------------------------------
# 9월3일(1주차)

공부한 내용 요약

---
```python
print("Hello, world")
```