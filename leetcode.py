def canJump(nums):
    max1 = 0
    for i in range(len(nums) - 1):
        if max1 < i:
            return False
        max1 = max(max1, i + nums[i])
    return True
def canJump1(nums: list[int]) -> bool:
    lastPos = n = len(nums) - 1
    for i in range(n, -1, -1):
        if i + nums[i] >= lastPos:
            lastPos = i
    return lastPos == 0

def test1():
    nums = [2, 3, 1, 1, 4]
    print(canJump(nums))
    list1 = [4, 3, 2]
    print(canJump(list1))
    print(canJump1(nums))
    print(canJump1(list1))


import heapq
def klargest(nums:list[int], k:int)->list[int]:
    if k > len(nums):
        print('invalid k-value')
        return -1
    heapq.heapify(nums)
    print(heapq.nlargest(k, nums))

def test2():
    li1 = [6,17, 9, 4, 3, 5, 8, 10, 1]
    k = 6
    kth_value = klargest(li1, k)
    #print(type(kth_value))
    #print(kth_value[5]) 

"""
27. Remove Element:
Given an integer in array nums and integer val, remove all occurances of val in nums in-place. The order of the element may be changed. 
Then return the number of elements in nums which are not equal to val. Consider the number of elements in nums which are  not equal to val be k.
"""
class solution1:
    def removeElement(self, nums: list[int], val: int) -> int:
        k = 0
        lst = []
        for i in range(len(nums)):
            if nums[i] != val:
                lst.append(nums[i])
                nums[k] = nums[i]
                print(lst)
                k += 1
                
      
        return k
'''
26. Remove Duplicates from sorted array:
Given an integer array nums sorted in non-decreasing order, remove the duplicates in-place such that each unique element appears only once. 
The relative order of the elements should be kept the same. Then return the number of unique elements in nums
Change the array nums such that the first k elements of nums contain the unique elements in the order they were present in nums initially. The remaining elements of nums are not important as well as the size of nums.
Return k.

'''
class solution2:
    def removeDuplicates(self, nums: list[int]) -> int:
        k = 0
        lst = []
        for i in range(1, len(nums)):
            if nums[k] != nums[i]:
                lst.append(nums[i])
                k += 1
                nums[k] = nums[i]
                
        print(lst)        
        return k + 1
                
def test3():
    nums = [7, 1, 2, 4, 3, 2, 2, 3, 5]
    val = 2
    sol1 = solution1()
    print(sol1.removeElement(nums, val))
def test4():
    nums = [0, 0, 1, 1, 2, 4, 4, 5, 6, 7, 7, 8, 9]
    sol2 = solution2()
    print(sol2.removeDuplicates(nums))
def main():
    test1()
    test2()
    test3()
    test4()



if __name__ == '__main__':
    main()