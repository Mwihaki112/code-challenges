# Code Challenges

Two Python solutions to algorithmic challenges covering linked list manipulation and array processing.

## How to Run

Make sure you have Python 3 installed, then run each file directly:

python3 count_positive_sum_negative.py
python3 merge_two_lists.py



No external dependencies required.

## Challenge 1: Count Positives, Sum Negatives(count_positive_sum_negative.py)

### Problem

Given an array of integers, return a list where the first element is the count of positive numbers and the second is the sum of all negative numbers. Returns an empty list if the array is empty.

### Approach

A single pass through the array using two accumulators — one counting positives, one summing negatives. Zeros are ignored.

### Complexity

Time: O(n) | Space: O(1)

### Example


Input:  [1, 2, 3, 4, -2, 3, -4, 5]
Output: [6, -6]



## Challenge 2: Merge Two Sorted Lists(merge_two_lists.py)

### Problem

Given two sorted linked lists, merge them into one sorted linked list and return the head.

### Approach

A dummy placeholder node is used as the starting point. A current pointer walks through both lists, always picking the smaller value and linking it to the result. Once one list runs out, the remaining nodes from the other are appended directly. The merged list is returned starting from placeholder.next.

### Complexity

Time: O(n + m) | Space: O(1)

### Example

Input:  1 -> 2 -> 4  and  1 -> 3 -> 4
Output: 1 -> 1 -> 2 -> 3 -> 4 -> 4 -> None


## Author
Agnes Ng'ang'a: https://github.com/Mwihaki112