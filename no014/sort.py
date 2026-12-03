# def min_inex(arr):
#     min_idx = 0
#     for i in range(1, len(arr)):
         # if arr[min_idx] > arr[i]:
#         if arr[i] < arr[min_idx]:
#             min_idx = i
#     return min_idx

# test_arr = [5, 2, 9, 1, 15, 6]
# foo = min_inex(test_arr)
 # print(foo)
# print(test_arr[foo])



# def min_inex(arr):
#     after = []
#     min_idx = 0
#     for _ in range(1, len(arr)):
#         for j in range(1, len(arr)):
#             if arr[min_idx] > arr[j]:
             # if arr[i] < arr[min_idx]:
#                 min_idx = j
#             after.append(arr[min_idx])
#             del arr[min_idx]
#     return after

# test_arr = [5, 2, 9, 1, 15, 6]

# foo = min_inex(test_arr)    
# print(foo)



# def min_inex(arr):
#     n = len(arr)
#     for i in range(0, n-1):
#         min_index = i
#         for j in range(i+1, n):
#             if arr[j] < arr[min_index]:
#                 min_index = j
#             arr[i], arr[min_index] = arr[min_index], arr[i]
#     return arr

# test_arr = [5, 2, 9, 1, 15, 6]

# print("test_arr:", test_arr)
# foo = min_inex(test_arr)    
# print(foo)



# def insertion_sort(arr, data):
#     find_index = -1
#     for i in range(1, len(arr)):
#         if arr[i] > data:
#             find_index = i
#             break
#     if find_index == -1:
#             return len(arr)
#     return find_index

# print("상황에 따른 삽입 위치(index) 찾기")
# foo = []
# ins_pos = insertion_sort(foo, 7)
# print("배열이 비어 있을때:", ins_pos)

# foo = [3, 5, 9, 12, 15]
# ins_pos = insertion_sort(foo, 7)
# print("배열에 이미 데이터가 있을때:", ins_pos)

# foo = [3, 5, 9, 12, 15]
# ins_pos = insertion_sort(foo, 7)
# print("끝까지 배열을 비교했을때:", ins_pos)



def insertion_sort(arr, data):
    find_index = -1
    for i in range(1, len(arr)):
        for j in range(i, 0, -1):
            if arr[j-1] > arr[j]:
                arr[j-1], arr[j] = arr[j], arr[j-1]
            
    return arr

before = [31, 5, 19, 12, 15]

print("before:", before)
after = insertion_sort(before)
print("after:", after)