import random
l = [random.randint(0, 100) for i in range(100)]
l.sort()
n = random.choice(l)
print(l)
print(n)


def LinearSearch(arr, element):
    for i in range(len(arr)):
        if arr[i] == element:
            return i
    return - 1
    


def BinarySearch(arr, element, low, high):
   
    arr.sort()  # binary search work on sorted array or list
    print(arr)
    while low <= high:
         mid = (low + high) // 2
         if arr[mid] == element:
            return mid
         elif arr[mid] < element:
            low = mid + 1
         else:
            high = mid - 1
    return -1
def Binary_Search(arr, target, l, r):
    arr.sort()
    m = (l + r) // 2
    if arr[m] == target:
        return m
    elif target > arr[m]:
       return Binary_Search(arr, target, m + 1, r)
    else:
        return Binary_Search(arr, target, l, m -1)


def main():
    arr = [1, 2, 3, 4, 5, 2, 1]
    result = LinearSearch(arr, 0)
    print(result)
    arr1 = [1, 2, 5, 6, 9, 12, 15, 7, 8]
    r1 = BinarySearch(arr1, 15, 0, len(arr1) - 1)
    r2 = Binary_Search(arr1, 15, 0, len(arr1) - 1)
    print(r1)
    print(r2)
#if __name__ == '__main__':
    #main()