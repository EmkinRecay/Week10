import time

def bubbleSort(arr):
    arrLength = len(arr)
    for i in range(arrLength):
        swapped = False
        for j in range(arrLength - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        if not swapped:
            break
    for z in range(len(arr)):
        print(arr[z], end="-->")

def bubbleSort2(arr):
    swapped = True
    while swapped:
        swapped = False
        for i in range(len(arr) - 1):
            if arr[i] > arr[i + 1]:
                swapped = True
                temp = arr[i+1]
                arr[i+1] = arr[i]
                arr[i] = temp
    for z in range(len(arr)):
        print(arr[z], end="-->")

Arr = [64, 34, 25, 12, 22, 11, 90]
t1 = time.time()
bubbleSort(Arr)
t2 = time.time()
print()
print(t2-t1)

Arr = [64, 34, 25, 12, 22, 11, 90]
t1 = time.time()
bubbleSort2(Arr)
t2 = time.time()
print()
print(t2-t1)
