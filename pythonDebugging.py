
import pdb 

def divide(a, b):
   try:
      result = a / b
   except ZeroDivisionError :
      print("Error: Division by zero is not allowed.")
   except TypeError:
      print("Error: Invalid input types. Both arguments must be numbers.")
   else:
      print(f"Result: {result}")
   finally:
      print("Division operation completed.")
breakpoint()
divide(10, 2)  # Result: 5.0, Division operation completed.
divide(10, 0)  # Error: Division by zero is not allowed, Division operation completed.
divide("10", 2)  # Error: Invalid input types. Both arguments must be numbers, Division operation completed.

divide(10, 2)
pdb.set_trace()
divide(15, 3)


'''
Dynamic Sliding windows algorithm

1. Given an array of N elements, what is the smallest subarray size such that the sum
 of the elements is greater than or equal to some constant S

 2. Given an array arr containing n integers and an integer k.
  Your task is to find the length of the longest Sub-Array with the sum of the elements equal to the given value k.
  example:  input: n = 6, k = 15 arr[]= [10, 5, 2, 7, 1, 9], output:  4, subarray = [5, 2, 7, 1]
            input n = 3, k = 6,  arr[] = [-1, 2, 3], output:  0

1. Naive (Brute force method) solution which can be done in O(N2) time
    For each element in array i, we iterate throught all other elements starting
    from i while the sum is less than s and finally stop once the sum is greater than S
'''    
'''
def subarray(arr, n, S):
   ans = inf
   for i in range(n):
      sum = 0
      for j in range(i, n):
         if (sum += arr[j] >= S):
            sum += arr[j]
            ans = min(ans, j - i + 1)
            break
         sum += arr[j]

   return ans


def subarray(arr, n, S):
   ans = inf
   l, sum = 0, 0
   for r in range(n):
      sum += a[r]
      while sum >= S:
         ans = min(ans, r - l + 1)
         sum -= arr[l++]
   return ans

'''