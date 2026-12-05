import numpy as np

n = int(input())
numbers = list(map(int, input().split()))

arr = np.array(numbers)

print("Maximum:", np.max(arr))
print("Minimum:", np.min(arr))
print("Mean:", np.mean(arr))
print("Sliced Array:", arr[1::2])

new_arr = arr + 5
print("Array after adding 5:", new_arr)
print("Mean:", format(np.mean(arr), ".2f"))