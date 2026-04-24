
import time

def algorithm_complexity_profiler(student_id):
    # Calculations based on Student ID
    target = int(str(student_id)[-2:])
    
    # Inputs
    search_list = list(range(10000))  # Fixed list for searching
    duplicate_list = [1, 5, 8, 12, 5, 20, 33]  # Small list for quadratic check
    
    print(f"--- Task 1: Profiler (Target: {target}) ---")
    results = []

    # 1. Linear Search
    start = time.time()
    for x in search_list:
        if x == target: break
    results.append(("Linear Search", time.time() - start))

    # 2. Binary Search
    start = time.time()
    low, high = 0, len(search_list) - 1
    while low <= high:
        mid = (low + high) // 2
        if search_list[mid] == target: break
        elif search_list[mid] < target: low = mid + 1
        else: high = mid - 1
    results.append(("Binary Search", time.time() - start))

    # 3. Quadratic (Duplicate Check)
    start = time.time()
    found_dup = False
    for i in range(len(duplicate_list)):
        for j in range(i + 1, len(duplicate_list)):
            if duplicate_list[i] == duplicate_list[j]:
                found_dup = True
    results.append(("Quadratic (Dup)", time.time() - start))

    # Output Table
    print("{:<20} {:<20}".format("Algorithm", "Time Taken (sec)"))
    for name, t in results:
        print("{:<20} {:<20.8f}".format(name, t))

# Example usage:
algorithm_complexity_profiler(253615)

import random
import time

# --- 1. THE SORTING ENGINES ---
def bubble_sort(arr):
    n = len(arr)
    comparisons = 0
    swaps = 0
    for i in range(n):
        for j in range(0, n - i - 1):
            comparisons += 1
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swaps += 1
    return arr, comparisons, swaps

def selection_sort(arr):
    n = len(arr)
    comparisons = 0
    swaps = 0
    for i in range(n):
        min_idx = i
        for j in range(i + 1, n):
            comparisons += 1
            if arr[j] < arr[min_idx]:
                min_idx = j
        arr[i], arr[min_idx] = arr[min_idx], arr[i]
        swaps += 1
    return arr, comparisons, swaps

def insertion_sort(arr):
    comparisons = 0
    swaps = 0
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

# --- 2. THE COMPARATOR LOGIC ---
def sorting_comparator(student_id):
    # Convert ID to string to extract digits
    id_str = str(student_id)
    # Get last three digits and add 50 for the list size
    list_size = int(id_str[-3:]) + 50
    
    # Generate a random unique list
    original_list = random.sample(range(10000), list_size)
    
    print(f"\n--- Task 3: Sorting Comparator (Size: {list_size}) ---")
    
    # Helper to measure time and collect data
    def get_metrics(sort_func, data):
        data_copy = data.copy()
        start_time = time.time()
        _, comps, swaps = sort_func(data_copy)
        duration = time.time() - start_time
        return duration, comps, swaps

    # This list connects the labels to the actual functions above
    methods = [
        ("Bubble Sort", bubble_sort), 
        ("Selection Sort", selection_sort), 
        ("Insertion Sort", insertion_sort)
    ]

    # Print Table Header
    print("{:<15} {:<15} {:<10} {:<10}".format("Algorithm", "Time (sec)", "Comps", "Swaps"))
    print("-" * 55)

    # Run each sort and print results
    for name, func in methods:
        t, c, s = get_metrics(func, original_list)
        print("{:<15} {:<15.6f} {:<10} {:<10}".format(name, t, c, s))

# --- 3. RUN THE PROGRAM ---
# Replace 123456 with your actual student ID
sorting_comparator(253615)

import time
import random

# ==========================================
# PART 1: ALGORITHM DEFINITIONS
# ==========================================

def bubble_sort(arr):
    n = len(arr)
    comparisons, swaps = 0, 0
    for i in range(n):
        for j in range(0, n - i - 1):
            comparisons += 1
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swaps += 1
    return arr, comparisons, swaps

def selection_sort(arr):
    n = len(arr)
    comparisons, swaps = 0, 0
    for i in range(n):
        min_idx = i
        for j in range(i + 1, n):
            comparisons += 1
            if arr[j] < arr[min_idx]:
                min_idx = j
        arr[i], arr[min_idx] = arr[min_idx], arr[i]
        swaps += 1
    return arr, comparisons, swaps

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

# ==========================================
# PART 2: ADDITIONAL EXERCISES LOGIC
# ==========================================

def run_additional_exercises(student_id):
    id_str = str(student_id)
    
    # --- 1. Algorithm Complexity Profiler ---
    print("--- 1. Algorithm Complexity Profiler ---")
    target = int(id_str[-2:])
    search_list = list(range(10000))
    dup_list = [10, 20, 30, 20, 40, 50] # Sample with duplicate 20
    
    # Linear Search
    t1 = time.time()
    for x in search_list:
        if x == target: break
    linear_time = time.time() - t1
    
    # Binary Search
    t2 = time.time()
    low, high = 0, len(search_list) - 1
    while low <= high:
        mid = (low + high) // 2
        if search_list[mid] == target: break
        elif search_list[mid] < target: low = mid + 1
        else: high = mid - 1
    binary_time = time.time() - t2
    
    print("{:<20} {:<20}".format("Algorithm", "Time (sec)"))
    print("{:<20} {:<20.8f}".format("Linear Search", linear_time))
    print("{:<20} {:<20.8f}".format("Binary Search", binary_time))
    print("-" * 40)

    # --- 2. Recursive vs. Iterative Analysis ---
    print("\n--- 2. Recursive vs. Iterative (Fibonacci) ---")
    n_fib = int(id_str[-1]) + 15
    
    t3 = time.time()
    a, b = 0, 1
    for _ in range(n_fib):
        a, b = b, a + b
    fib_time = time.time() - t3
    
    print("{:<20} {:<15} {:<15}".format("Problem Size (n)", "Time (sec)", "Result"))
    print("{:<20} {:<15.8f} {:<15}".format(n_fib, fib_time, a))
    print("-" * 40)

    # --- 3. Sorting Algorithm Visual Comparator ---
    print("\n--- 3. Sorting Algorithm Visual Comparator ---")
    list_size = int(id_str[-3:]) + 50
    test_arr = random.sample(range(10000), list_size)
    
    print("{:<15} {:<15} {:<10} {:<10}".format("Algorithm", "Time (sec)", "Comps", "Swaps"))
    
    for name, func in [("Bubble", bubble_sort), ("Selection", selection_sort), ("Insertion", insertion_sort)]:
        start = time.time()
        _, c, s = func(test_arr.copy())
        duration = time.time() - start
        print("{:<15} {:<15.6f} {:<10} {:<10}".format(name, duration, c, s))

# ==========================================
# PART 3: EXECUTION
# ==========================================
# REPLACE WITH YOUR ACTUAL STUDENT ID
MY_STUDENT_ID = 253615
run_additional_exercises(MY_STUDENT_ID)