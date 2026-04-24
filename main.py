# Step 1: Define an algorithm in pseudocode (as comments)
# 1. Assume the first number is the Largest
# 2. Compare each number with the current Largest
# 3. If a number is larger, update the Largest
# 4. Return the Largest number

# Step 2: Implement it in Python
numbers = [10, 5, 20, 8, 15]
largest = numbers[0]

for num in numbers:
    if num > largest:
        largest = num

print("Largest number:", largest)

# Try It: Write pseudocode for finding the smallest number in a list, 
# then implement it in Python.

# Pseudocode:
# 1. Start with a list of numbers.
# 2. Assume the first number is the smallest.
# 3. Look at each number in the list.
# 4. If a number is less than the current smallest, update the smallest.
# 5. After checking all numbers, print the result.

numbers = [10, 5, 20, 8, 15]
smallest = numbers[0]

for num in numbers:
    if num < smallest:
        smallest = num

print("Smallest number:", smallest)

# Step 1: Define a simple linear loop (O(n))
def print_items(items):
    for item in items:
        print(item)

# Step 2: Observe the number of operations relative to input size
sample = list(range(10)) # Using 10 instead of 100 for shorter output
print_items(sample)

# Try It: Create two functions — one that prints pairs (nested loop, O(n²)) 
# and one that prints just the first item (O(1)).

# 1. Constant Time Function - O(1)
# No matter how big the list is, this only ever does one operation.
def print_first_item(items):
    print(f"O(1) Output (First item): {items[0]}")

# 2. Quadratic Time Function - O(n²)
# This uses a nested loop. If the list has 4 items, it does 16 operations (4x4).
def print_pairs(items):
    print("O(n²) Output (Pairs):")
    for i in items:
        for j in items:
            print(f"({i}, {j})", end=" ")
    print() # New line for cleanliness

# Test the functions
sample_data = [1, 2, 3, 4]

print_first_item(sample_data)
print("---")
print_pairs(sample_data)

# --- Linear Search ---
def linear_search(arr, target):
    for i in range(len(arr)):
        if arr[i] == target:
            return i
    return -1

data = [3, 5, 2, 4, 9]
print(f"Linear Search Found at index: {linear_search(data, 4)}")

# --- Binary Search (Requires Sorted Data) ---
def binary_search(arr, target):
    low = 0
    high = len(arr) - 1
    while low <= high:
        mid = (low + high) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1

sorted_data = [1, 3, 5, 7, 9, 11]
print(f"Binary Search Found at index: {binary_search(sorted_data, 7)}")

# Try It: Modify the linear search to count the number of comparisons 
# made before finding the target.

def linear_search_with_count(arr, target):
    comparisons = 0
    for i in range(len(arr)):
        comparisons += 1  # Increment every time we check a number
        if arr[i] == target:
            print(f"Number of comparisons made: {comparisons}")
            return i
    
    # If the loop finishes without finding the target
    print(f"Number of comparisons made: {comparisons}")
    return -1

# Test the function
data = [3, 5, 2, 4, 9]
target_value = 4

index = linear_search_with_count(data, target_value)
print(f"Found {target_value} at index: {index}")

# --- Bubble Sort ---
def bubble_sort(arr):
    n = len(arr)
    for i in range(n):
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                # Swap elements
                arr[j], arr[j + 1] = arr[j + 1], arr[j]

to_sort = [64, 34, 25, 12, 22, 11, 90]
bubble_sort(to_sort)
print("Bubble Sorted list:", to_sort)

# --- Selection Sort ---
def selection_sort(arr):
    for i in range(len(arr)):
        min_idx = i
        for j in range(i + 1, len(arr)):
            if arr[j] < arr[min_idx]:
                min_idx = j
        arr[i], arr[min_idx] = arr[min_idx], arr[i]

sample_selection = [29, 10, 14, 37, 13]
selection_sort(sample_selection)
print("Selection Sorted list:", sample_selection)

# Try It: Trace how many comparisons are made for different 
# target values and relate to O(log n).

def binary_search_trace(arr, target):
    low = 0
    high = len(arr) - 1
    comparisons = 0
    
    print(f"Searching for {target} in {arr}")
    
    while low <= high:
        comparisons += 1
        mid = (low + high) // 2
        print(f"Comparison {comparisons}: Checking index {mid} (Value: {arr[mid]})")
        
        if arr[mid] == target:
            print(f"Found! Total comparisons: {comparisons}")
            return mid
        elif arr[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
            
    print(f"Not found. Total comparisons: {comparisons}")
    return -1

# Test with the sorted list from your manual
sorted_data = [1, 3, 5, 7, 9, 11]

# Try finding 7
binary_search_trace(sorted_data, 7)
print("-" * 30)
# Try finding 1 (to see how it moves left)
binary_search_trace(sorted_data, 1)

import time
import random

# Generate 10,000 random numbers
data = random.sample(range(100000), 10000)

# Measure Built-in Sort
start = time.time()
sorted_data = sorted(data)
print(f"Built-in sort time: {time.time() - start:.6f} seconds")

# Note: Running Bubble Sort on 10,000 items will be very slow!

# Try It: Count the number of swaps that occur during the bubble sort of a list.

def bubble_sort_with_swap_count(arr):
    n = len(arr)
    total_swaps = 0
    
    for i in range(n):
        for j in range(0, n - i - 1):
            # Check if the left number is bigger than the right number
            if arr[j] > arr[j + 1]:
                # Perform the swap
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                total_swaps += 1  # Count this swap
                
    print(f"Total swaps performed: {total_swaps}")
    return arr

# Test with the list from your manual
to_sort = [64, 34, 25, 12, 22, 11, 90]

print(f"Original list: {to_sort}")
sorted_list = bubble_sort_with_swap_count(to_sort)
print(f"Sorted list:   {sorted_list}")

# Step 1: Implement selection sort
def selection_sort(arr):
    for i in range(len(arr)):
        min_idx = i
        for j in range(i + 1, len(arr)):
            if arr[j] < arr[min_idx]:
                min_idx = j
        # Swap the found minimum element with the first element
        arr[i], arr[min_idx] = arr[min_idx], arr[i]

# Step 2: Test and observe performance
sample_data = [29, 10, 14, 37, 13]
selection_sort(sample_data)
print("Selection Sorted list:", sample_data)

# Try It: Compare the number of comparisons and swaps in 
# selection sort vs bubble sort.

def selection_sort_with_counters(arr):
    comparisons = 0
    swaps = 0
    n = len(arr)
    
    for i in range(n):
        min_idx = i
        for j in range(i + 1, n):
            comparisons += 1 # Every check inside the inner loop
            if arr[j] < arr[min_idx]:
                min_idx = j
        
        # In Selection Sort, we swap once per outer loop iteration 
        # (even if the element stays in place, or you can add an 'if' to be precise)
        arr[i], arr[min_idx] = arr[min_idx], arr[i]
        swaps += 1
        
    print(f"Selection Sort -> Comparisons: {comparisons}, Swaps: {swaps}")

def bubble_sort_with_counters(arr):
    comparisons = 0
    swaps = 0
    n = len(arr)
    
    for i in range(n):
        for j in range(0, n - i - 1):
            comparisons += 1 # Every check between neighbors
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swaps += 1
                
    print(f"Bubble Sort    -> Comparisons: {comparisons}, Swaps: {swaps}")

# Test with the same list to compare fairly
test_list_1 = [29, 10, 14, 37, 13]
test_list_2 = test_list_1.copy()

print(f"Testing with list: {test_list_1}")
selection_sort_with_counters(test_list_1)
bubble_sort_with_counters(test_list_2)

# Step 1: Implement insertion sort
def insertion_sort(arr):
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        # Move elements of arr[0..i-1] that are greater than key
        # to one position ahead of their current position
        while j >= 0 and key < arr[j]:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key

# Step 2: Test and measure performance
arr = [12, 11, 13, 5, 6]
insertion_sort(arr)
print("Insertion Sorted array:", arr)

# Try It: Analyze insertion sort's performance when the list is already sorted.

def insertion_sort_with_trace(arr):
    comparisons = 0
    # We start from the second element
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        
        # This is where the magic happens:
        # If the list is already sorted, the 'key < arr[j]' check 
        # fails immediately, and the while loop never runs!
        
        comparisons += 1 # Counting the check made by the 'while' condition
        while j >= 0 and key < arr[j]:
            arr[j + 1] = arr[j]
            j -= 1
            # (Note: strictly speaking, we count comparisons here too)
            
        arr[j + 1] = key
        
    print(f"Total outer-loop comparisons: {comparisons}")
    return arr

# Test 1: Already Sorted List
sorted_list = [1, 2, 3, 4, 5]
print("Testing with already sorted list...")
insertion_sort_with_trace(sorted_list)

# Test 2: Reverse Sorted List (Worst Case)
reverse_list = [5, 4, 3, 2, 1]
print("\nTesting with reverse sorted list...")
# (In a reverse list, the while loop runs many times for each item)
insertion_sort_with_trace(reverse_list)

import time
import random

# Step 1: Generate sample data
# Generates 10,000 random numbers
data = random.sample(range(100000), 10000)

# Step 2: Compare performance of Python's built-in sort (Timsort)
start = time.time()
sorted_data = sorted(data) # O(n log n)
print("Built-in sort time:", time.time() - start)

# Step 3: Bubble Sort (intentionally slow for demonstration)
def bubble_sort(arr):
    n = len(arr)
    for i in range(n):
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr

# Try It: Experiment with different input sizes and compare the 
# runtime of algorithms using the time module.

import time
import random

def compare_runtimes(size):
    # Generate a random list of the given size
    test_data = [random.randint(1, 100000) for _ in range(size)]
    
    print(f"--- Testing List Size: {size} ---")

    # 1. Test Built-in Python Sort (Timsort - O(n log n))
    data_copy_1 = test_data.copy()
    start = time.time()
    data_copy_1.sort()
    end = time.time()
    print(f"Built-in Sort: {end - start:.6f} seconds")

    # 2. Test Selection Sort (O(n^2))
    # We use Selection Sort because Bubble Sort is even slower.
    data_copy_2 = test_data.copy()
    
    def selection_sort(arr):
        for i in range(len(arr)):
            min_idx = i
            for j in range(i + 1, len(arr)):
                if arr[j] < arr[min_idx]:
                    min_idx = j
            arr[i], arr[min_idx] = arr[min_idx], arr[i]

    start = time.time()
    selection_sort(data_copy_2)
    end = time.time()
    print(f"Selection Sort: {end - start:.6f} seconds\n")

# Run the experiment with different sizes
compare_runtimes(100)   # Small
compare_runtimes(1000)  # Medium
compare_runtimes(5000)  # Larger (Selection Sort will start to feel slow here)