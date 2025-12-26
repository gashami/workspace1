import random
import time

class search(object):
    def __init__(self, arr, target):
        self.arr = arr
        self.target = target
    
    def binarySearch(self, left, right):
        mid = (left + right) // 2
        if self.target == self.arr[mid]:
            return mid
        elif self.target > self.arr[mid]:
            return self.binarySearch(mid + 1, right)
        else:
            return self.binarySearch(left, mid -1)

class SortClass(object):

    def merge(self, left, right):
        output = []
        i = j = 0
        while (i < len(left) and j < len(right)):
            if left[i] < right[j]:
                output.append(left[i])
                i += 1                
            else:
                output.append(right[j])
                j += 1
        output.extend(left[i:])
        output.extend(right[j:])
        
        return output

    def merge_sort(self, data):
        length = len(data)
        if length == 1:
            return data
        mid = length // 2        
        left_half = self.merge_sort(data[:mid])
        right_half = self.merge_sort(data[mid:])

        return self.merge(left_half, right_half)
    def partition(self, data, low, high):
        pivot = data[high]
        i = low - 1
        for j in range(low, high):
            if data[j] <= pivot:
                i += 1
                data[i], data[j] = data[j], data[i]
        data[i + 1], data[high] = data[high], data[i + 1]
        return i + 1
    def quick_sort(self, data, low, high):
        if low < high:
            pi = self.partition(data, low, high)
            self.quick_sort(data, low, pi-1)
            self.quick_sort(data, pi+1, high)

    def bubbleSort(self, data:list[int]) -> list[int]:
        for i in range(len(data)-1):
            swapped = False
            for j in range(len(data) - i - 1):
                if data[j] > data[j+1]:
                    data[j], data[j+1] = data[j+1], data[j]
                    swapped = True
            if not swapped:
                break
        return data	
                
    


def main():
    start = time.time()
    num = 100
    data = [random.randint(1, num + 1) for x in range(num)]
    print(data)
    array = [1, 2, 3, 4, 5, 6, 7, 8, 9]
    bs = search(array, 6)
    target = bs.binarySearch(0, len(array))
    print(target)
    
    sortCls = SortClass()

    unsorted_list = [2, 4, 1, 5, 7, 2, 6, 1, 1, 6, 4, 10, 33, 5, 7, 23]
    sorted_list = sortCls.merge_sort(unsorted_list)
    print(unsorted_list)
    print(sorted_list)

    sortCls.quick_sort(unsorted_list, 0, len(unsorted_list) -1)
    print(unsorted_list)

    sortCls.quick_sort(data, 0, len(data) -1)
    print(data)
    end = time.time()
    print(end - start)
    
    
	start = time.time()
	startTime = datetime
	sortedList = sortCls.bubbleSort(unsorted_list)
	end = time.time()
	print(end - start)

if __name__ == '__main__':
    main()