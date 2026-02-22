"""
___________unit-1 assignment_____________
Name-Pragya Agarwal
Program-Btech CSE (CORE)
Section-A
Subject-Data Structure
Roll No.-2501010161

• Recursive factorial and recursive Fibonacci (naive + memoized recommended)
• Time & space complexity for both, with clear justification (why Fibonacci naive is
inefficient)
• Tower of Hanoi recursion + trace for N=3 + time complexity
• Recursive binary search + recurrence-based complexity explanation """


print ("_________1.Recursive Factorial_________ ")
"""Define-
      Factorial of n: 𝑛!=𝑛×(𝑛−1)!

      Base case:0!=1"""

def factorial(n):
    if n == 0 or n == 1:   # Base case
        return 1
    else:
        return n * factorial(n-1)

# Test
n = 5
print("Factorial:", factorial(n))

"""Time Complexity
T(n) = T(n-1) + O(1)
Time Complexity = O(n)

Space Complexity

Due to recursion stack = O(n)"""

print("________2.Recursive Fibonacci_________")
"""
Fibonacci Formula=F(n)=F(n−1)+F(n−2)

Base case:F(0)=0,F(1)=1"""

print("a.Naive Recursive Fibonacci Code")

def fib_naive(n):
    if n <= 1:
        return n
    return fib_naive(n-1) + fib_naive(n-2)

print(f"fib_naive:{fib_naive(6)}")

"""
Time Complexity = O(2^n) (Exponential)
Very slow because it recalculates same values again and again

Space Complexity

Recursion stack = O(n)"""
print("b.Memoized Fibonacci")
def fib_memo(n, memo={}):
    if n in memo:
        return memo[n]
    if n <= 1:
        return n
    memo[n] = fib_memo(n-1, memo) + fib_memo(n-2, memo)
    return memo[n]

print(f"fib_memo:{fib_memo(6)}")
"""
Time Complexity = O(n)

Because each value is computed only once

Q.Why Naive Fibonacci is Inefficient?
Repeats calculations (overlapping subproblems)
Example: fib(5) calculates fib(3) many times
Leads to exponential time"""

print("_________3.Tower of Hanoi (Recursion + Trace for N=3)_________")

def tower_of_hanoi(n, source, auxiliary, destination):
    if n == 1:
        print("Move disk 1 from", source, "to", destination)
        return
    tower_of_hanoi(n-1, source, destination, auxiliary)
    print("Move disk", n, "from", source, "to", destination)
    tower_of_hanoi(n-1, auxiliary, source, destination)

# Test for N=3
tower_of_hanoi(3, 'A', 'B', 'C')

"""Trace for N = 3

Moves:

Move disk 1 from A → C
Move disk 2 from A → B
Move disk 1 from C → B
Move disk 3 from A → C
Move disk 1 from B → A
Move disk 2 from B → C
Move disk 1 from A → C
Total Moves = 2𝑛−1=7

Time Complexity = O(2^n)

  Space Complexity

Recursion stack = O(n)"""

print("4._______Recursive Binary Search + Recurrence_______")

def binary_search(arr, key, low, high):
    if low > high:
        return -1
    
    mid = (low + high) // 2
    
    if arr[mid] == key:
        return mid
    elif key < arr[mid]:
        return binary_search(arr, key, low, mid - 1)
    else:
        return binary_search(arr, key, mid + 1, high)

# Test
arr = [2, 5, 8, 12, 16, 23, 38]
key = 16
print("Index:", binary_search(arr, key, 0, len(arr)-1))

"""Recurrence Relation Explanation

Each step halves the array:T(n)=T(n/2)+O(1)

Time Complexity
   Best Case: O(1)
   Worst Case: O(log n)
   Overall: O(log n)

Space Complexity
  Recursive stack = O(log n)"""