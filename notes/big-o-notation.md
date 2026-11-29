# Big O Notation Cheat Sheet

![Big-O Complexity Chart](big-o-chart.png)

## Complexity Classes (best → worst)

| Big O        | Name          | n = 10 | n = 100   | n = 1,000  | Example                                  |
|--------------|---------------|--------|-----------|------------|------------------------------------------|
| O(1)         | Constant      | 1      | 1         | 1          | Hash map lookup, array index             |
| O(log n)     | Logarithmic   | ~3     | ~7        | ~10        | Binary search                            |
| O(n)         | Linear        | 10     | 100       | 1,000      | Single loop over array                   |
| O(n log n)   | Linearithmic  | ~33    | ~664      | ~9,966     | Merge sort, heap sort, `sorted()`        |
| O(n²)        | Quadratic     | 100    | 10,000    | 1,000,000  | Nested loops, bubble sort                |
| O(2ⁿ)        | Exponential   | 1,024  | ~1.3e30   | —          | Subsets, naive recursive Fibonacci       |
| O(n!)        | Factorial     | ~3.6M  | —         | —          | Permutations, brute-force TSP            |

## Rough Limits (≈10⁸ simple ops/sec)

| Input size n   | Max acceptable complexity |
|----------------|---------------------------|
| n ≤ 10         | O(n!)                     |
| n ≤ 20         | O(2ⁿ)                     |
| n ≤ 500        | O(n³)                     |
| n ≤ 10⁴        | O(n²)                     |
| n ≤ 10⁶        | O(n log n)                |
| n ≤ 10⁸        | O(n)                      |
| n > 10⁸        | O(log n) or O(1)          |

## Data Structure Operations (average case)

| Structure            | Access   | Search   | Insert   | Delete   | Space |
|----------------------|----------|----------|----------|----------|-------|
| Array / Python list  | O(1)     | O(n)     | O(n)*    | O(n)     | O(n)  |
| Stack                | O(n)     | O(n)     | O(1)     | O(1)     | O(n)  |
| Queue (`deque`)      | O(n)     | O(n)     | O(1)     | O(1)     | O(n)  |
| Linked List          | O(n)     | O(n)     | O(1)**   | O(1)**   | O(n)  |
| Hash Map / Set       | —        | O(1)     | O(1)     | O(1)     | O(n)  |
| Binary Search Tree   | O(log n) | O(log n) | O(log n) | O(log n) | O(n)  |
| Heap (`heapq`)       | O(1) top | O(n)     | O(log n) | O(log n) | O(n)  |
| Trie                 | —        | O(L)     | O(L)     | O(L)     | O(N·L)|

\* `append` is amortized O(1); insert at front/middle is O(n).
\** Given a reference to the node. Unbalanced BST worst case is O(n); hash map worst case is O(n).

## Sorting Algorithms

| Algorithm       | Best        | Average     | Worst       | Space    | Stable |
|-----------------|-------------|-------------|-------------|----------|--------|
| Bubble Sort     | O(n)        | O(n²)       | O(n²)       | O(1)     | Yes    |
| Insertion Sort  | O(n)        | O(n²)       | O(n²)       | O(1)     | Yes    |
| Selection Sort  | O(n²)       | O(n²)       | O(n²)       | O(1)     | No     |
| Merge Sort      | O(n log n)  | O(n log n)  | O(n log n)  | O(n)     | Yes    |
| Quick Sort      | O(n log n)  | O(n log n)  | O(n²)       | O(log n) | No     |
| Heap Sort       | O(n log n)  | O(n log n)  | O(n log n)  | O(1)     | No     |
| Counting Sort   | O(n + k)    | O(n + k)    | O(n + k)    | O(k)     | Yes    |
| Timsort (`sorted`) | O(n)     | O(n log n)  | O(n log n)  | O(n)     | Yes    |

## Common Patterns

| Pattern                      | Time        | Space    |
|------------------------------|-------------|----------|
| Two pointers                 | O(n)        | O(1)     |
| Sliding window               | O(n)        | O(k)     |
| Binary search                | O(log n)    | O(1)     |
| Prefix sums                  | O(n) build, O(1) query | O(n) |
| BFS / DFS (graph)            | O(V + E)    | O(V)     |
| Tree traversal               | O(n)        | O(h)     |
| Top-k with heap              | O(n log k)  | O(k)     |
| Bucket sort (top-k frequent) | O(n)        | O(n)     |
| Backtracking (subsets)       | O(n · 2ⁿ)   | O(n)     |
| Backtracking (permutations)  | O(n · n!)   | O(n)     |
| 1D DP                        | O(n)        | O(n)     |
| 2D DP                        | O(n · m)    | O(n · m) |

## Rules of Thumb

- Drop constants: O(2n) → O(n).
- Drop lower-order terms: O(n² + n) → O(n²).
- Sequential steps add: O(n) + O(m) → O(n + m).
- Nested steps multiply: loop in loop → O(n · m).
- Halving the input each step → O(log n).
- Recursion: branches^depth (e.g. 2 calls, depth n → O(2ⁿ)).
- Recursion depth counts toward space (call stack).
