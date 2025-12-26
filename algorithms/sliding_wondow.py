
'''
Maximum/Minimum Subarray Sum:
Longest Substring with K Distinct Characters:
Longest Subarray with Ones after Replacement:
Find All Anagrams in a String:
Smallest Subarray with Sum at Least K:
Maximum Consecutive Ones after Flipping Zeros:
Minimum Window Substring:
Longest Repeating Character Replacement:
Fruit Into Baskets:
Subarrays with Product Less than K:


https://builtin.com/data-science/sliding-window-algorithm

!. Kadane’s Algorithm

'''

'''
Given an array of N elements, what is the smallest subarray size such that the sum of its elements is greater than or equal to a constant S? 
Suppose S = 15, and arr = [5, 1, 3, 5, 10, 7, 4, 9, 2, 8], N = len(arr) = 10.
'''

import sys
MAX_SIZE = sys.maxsize
MIN_SIZE = -sys.maxsize - 1

print(MAX_SIZE)
print(MIN_SIZE)


class SlidingWindow:
    def __init__(self, Arr,  length):
        self.Arr = Arr
        self.length = length
        
        
    def maxSumSubarrySW(self, k) -> int:
        if self.length < k:
             print("Invalid")
             return -1
        wSum, mSum = sum(self.Arr[:k]), MIN_SIZE
        for i in range(k, self.length):
            wSum = wSum + self.Arr[i] - self.Arr[i -k]
            mSum = max(mSum, wSum)
        return mSum

    def maxSubArray(self, nums):
        local_max = MIN_SIZE
        global_max = 0
        for x in nums:
            local_max = max(x, local_max + x)
            global_max = max(local_max, global_max)
            print(global_max)
        return global_max
    #  Given an array of N elements, what is the smallest subarray size such that the sum of its elements is greater than or equal to a constant S.
    #  suppose S= 15, arr = [5, 1, 3, 5, 10, 7, 4, 9, 2, 8] N = 10
    def minSubArrayLen(self, S):
         ans = MAX_SIZE
         wSum, l = 0, 0
         for r in range(self.length):
              wSum += self.Arr[r]
              while wSum > S:
                   ans = min(ans, r-l+1)
                   wSum -= self.Arr[l]
                   l += 1
         return ans
                   
def main():
    #breakpoint()
    arr = [5, 1, 3, 5, 10, 7, 4, 9, 2, 8]
    size = len(arr)
    sWindow = SlidingWindow(arr, size)
    maxSum = sWindow.maxSumSubarrySW(3)
    #print(maxSum)
    a1 = [3,1,7,11,2,9,8,21,62,33,19]
    n = len(a1)
    sWin = SlidingWindow(a1, n)
    minLen = sWin.minSubArrayLen(152)
    print(minLen)

    data = [4 , -1 , 0 , 4 , -7 , 2 , -3 , -2 , 3 , 1 , 7 , 3 , -5 , 2 , -3 , 2 , 9 , -5 , 3 , -2]
    nums = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
    print(sWin.maxSubArray(data)) 
     
if __name__ == "__main__":
    main()
     

'''
def maxSubArraySum(arr, size):
    mSum = -maxsize - 1
    cSum = 0
    l, r, s = 0, 0, 0
    for i in range(size):
        cSum =+ arr[i]
        mSum = max(cSum, cSum)
        l = s
        r = i+1
        if cSum < 0:
            cSum = 0
            s = i+1
   print(


lst = [1, 2, 3, 4, 5, 6, 7, 8, 9]

def slidingWindow(elements, window_size):
    if len(elements) <= window_size:
         return elements
    for i in range(len(elements) - window-size + 1):
        print(elements[i:i+wndow_size])
slidingWindow(lst, 3)


def max_Subarray_sum(nums, k):
    #max_sum = float('-inf')
    window_sum = sum(nums[:k]
    max_sum = window_sum
    for i in range(k, len(nums)):
         window_sum += nums[i] - nums[i -k]
         max_sum = max(max_sum, widnow_sum)
    return max_sum




def minSubarryCount(arr, S):
    minCount, n = float('inf'), len(arr)
    for i in range(n - 1):
        loc_sum, count = 0, 0
        for j in range(i, n):
            loc_sum += arr[j]
            count += 1
            if loc_sum > S:
                break
    return count


def minSubarrayCountWindow(arr, S):
    minCount, n, l, wSum = float('inf'), len(arr), 0, 0
    for r in range(n - 1):
        wSum += arr[r]
        while wSum > S:
            minCount = min(minCount, r - l + 1)
            l += 1
    return minCount
def maxSumSubarrySW(A, n, k):
    wSum, cSum = sum(A[:k]), float('inf')
    for i in range(k, n):
        wSum = wSum + A[i] - A[i -k]
        cSum = max(CSum, wSum)
    return cSum

'''
