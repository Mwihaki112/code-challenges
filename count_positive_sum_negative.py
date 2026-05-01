def count_positive_sum_negative(arr):
    if not arr:
        return []
    
    positive = 0
    negative = 0

    for num in arr:
        if num > 0:
            positive += 1
        elif num < 0:
            negative += num

    return [positive, negative]

print(count_positive_sum_negative([1, 2, 3, 4, -2, 3, -4, 5]))