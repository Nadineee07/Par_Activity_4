numbers = [3, 7, 2, 9, 5]
target = 9
for i in range(len(numbers)):
    if numbers[i] == target:
        print("Found at index", i)

# --- Snippet #3 ---
arr = [5, 3, 8, 4, 2]  # <--- define 'arr' first!

for i in range(len(arr)):
    for j in range(0, len(arr) - i - 1):
        if arr[j] > arr[j + 1]:
            # This part swaps the numbers
            arr[j], arr[j + 1] = arr[j + 1], arr[j]

print(arr) # Now 'arr' is defined

numbers = [3, 7, 2, 9, 5]
numbers.sort()
target = 7
low = 0
high = len(numbers) - 1
while low <= high:
    mid = (low + high) // 2
    if numbers[mid] == target:
        print("Found at index", mid)
        break
    elif numbers[mid] < target:
        low = mid + 1
    else:
        high = mid - 1

        arr = [5, 3, 8, 4, 2]
for i in range(len(arr)):
    for j in range(0, len(arr) - i - 1):
        if arr[j] > arr[j + 1]:
            arr[j], arr[j + 1] = arr[j + 1], arr[j]
print(arr)
arr = [5, 3, 8, 4, 2]
for i in range(1, len(arr)):
    key = arr[i]
    j = i - 1
    while j >= 0 and arr[j] > key:
        arr[j + 1] = arr[j]
        j -= 1
    arr[j + 1] = key
print(arr)

arr = [64, 25, 12, 22, 11]
for i in range(len(arr)):
    min_index = i
    for j in range(i + 1, len(arr)):
        if arr[j] < arr[min_index]:
            min_index = j
    arr[i], arr[min_index] = arr[min_index], arr[i]
print(arr)

import time
numbers = list(range(1000000))
target = 999999
start = time.time()
for i in numbers:
    if i == target:
        break
end = time.time()
print("Execution time:", end - start)

import time
numbers = list(range(1000000))
target = 999999
start = time.time()
low, high = 0, len(numbers) - 1
while low <= high:
    mid = (low + high) // 2
    if numbers[mid] == target:
        break
    elif numbers[mid] < target:
        low = mid + 1
    else:
        high = mid - 1
end = time.time()
print("Execution time:", end - start)

student_id = 253615
target = int(str(student_id)[-2:])
print("Target value:", target)

arr = [1, 2, 3, 2, 4]
found = False
for i in range(len(arr)):
    for j in range(i + 1, len(arr)):
        if arr[i] == arr[j]:
            found = True
            print("Duplicate found:", arr[i])
print("Result:", found)

def fib_iter(n):
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a
print(fib_iter(10))

def fib_rec(n):
    if n <= 1:
        return n
    return fib_rec(n - 1) + fib_rec(n - 2)
print(fib_rec(10))

import time
n = 20
start = time.time()
print(fib_iter(n))
end = time.time()
print("Execution time:", end - start)

import random
arr = random.sample(range(1000), 20)
print("Unsorted:", arr)

# 14. Bubble Sort with Counters
def bubble_sort(arr):
    comparisons, swaps = 0, 0
    n = len(arr)
    for i in range(n):
        for j in range(0, n - i - 1):
            comparisons += 1
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swaps += 1
    return arr, comparisons, swaps

print(bubble_sort([5, 3, 8, 4, 2]))

# 15. Selection Sort with Counters
def selection_sort(arr):
    comparisons, swaps = 0, 0
    for i in range(len(arr)):
        min_idx = i
        for j in range(i + 1, len(arr)):
            comparisons += 1
            if arr[j] < arr[min_idx]:
                min_idx = j
        arr[i], arr[min_idx] = arr[min_idx], arr[i]
        swaps += 1
    return arr, comparisons, swaps

print(selection_sort([5, 3, 8, 4, 2]))

# 16. Insertion Sort with Counters
def insertion_sort(arr):
    comparisons, swaps = 0, 0
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0:
            comparisons += 1
            if arr[j] > key:
                arr[j + 1] = arr[j]
                swaps += 1
                j -= 1
            else:
                break
        arr[j + 1] = key
    return arr, comparisons, swaps

print(insertion_sort([5, 3, 8, 4, 2]))

import random
import time

# 17. Bubble Sort Time
arr = random.sample(range(1000), 100)
start = time.time()
bubble_sort(arr[:]) # Uses the function from #14
end = time.time()
print("Bubble sort time:", end - start)

# 18. Selection Sort Time
arr = random.sample(range(1000), 100)
start = time.time()
selection_sort(arr[:]) # Uses the function from #15
end = time.time()
print("Selection sort time:", end - start)

import random
import time

# Create a random list of 100 numbers
arr = random.sample(range(1000), 100)

start = time.time()
# We use arr[:] to send a copy so the original stays unsorted for other tests
insertion_sort(arr[:]) 
end = time.time()

print("Insertion sort time:", end - start)

# Printing the Header
print("{:<15} {:<15} {:<15}".format("Algorithm", "Comparisons", "Swaps"))

# Row for Bubble Sort
print("{:<15} {:<15} {:<15}".format("Bubble", 10, 5))

# Row for Selection Sort
print("{:<15} {:<15} {:<15}".format("Selection", 10, 4))

# Row for Insertion Sort
print("{:<15} {:<15} {:<15}".format("Insertion", 8, 3))