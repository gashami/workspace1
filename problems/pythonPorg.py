
from collections import Counter
from typing import List
import heapq
import sys
import math




def max_ele(data):
    max_index = 0
    for j in range(len(data)):
         if data[j] > data[max_index]:
              max_index = j
    print(max_index)
    return data[max_index]

def min_ele(data):
    min_index = 0 #sys.maxsize
    for j in range(len(data)):
         if data[j] < data[min_index]:
              min_index = j
    print(min_index)
    return data[min_index]

def flat_2d_array(input):
    '''
     The Kth Samllest Number in multiplication table. 
     Given the height m and lenght n of m*n multiplication table and positve integer k. the function return the kth smallest number of the table
    '''
    array_1d = [j for i in input for j in i]
    return array_1d
def kthSmallest(input, k):
     ksmallest = heapq.nsmallest(k, input)
     print(ksmallest)
     return ksmallest[-1]
    
def nSmallest_nLargest():
    l1 = [5, 12, 93, 1, 53, 17, 9]
    l2 = [4.8, 9.2, 12.6, 47.3, 16.5]
    
    print(heapq.nsmallest(3, l1))
    print(heapq.nlargest(3, l1))
    
    print(heapq.nsmallest(3, l2))
    print(heapq.nlargest(3, l2))
    

def highest_freq(arr):
     count = Counter(arr)
     return max(count, key=count.get)

def sum_digit(n):
   if n == 0:
      return 0
   return (n % 10) + sum_digit(n//10)
      

def find_brute(T, P):
     n, m = len(T), len(P)
     for i in range(n - m+1):
          k=0
          while k < m and T[i+k] == P[k]:
              k+=1
          if k == m:
            print(i+m)
            print(T[i:i+m])            
            return i
     return -1

def get_all_substring(iString):
    l = len(iString)
    return [iString[i:j+1] for i in range(l) for j in range(i, l) if len(iString[i:j+1]) > 1]
    
    
def get_all_subsequences(sequences):
     n = len(sequences)
     size = int(math.pow(2, n))
     return [sequences[j] for i in range(1, size) for j in range(n) if (i & (1 <<j))]

class SolutionRoman:
    '''
     Roman numerals are represented by seven alphabets I, V, X, L, C, D, M. The roman system is not positional . The total value of the
     number is the sum of the symbols. A symbole can represent upto 3 times. The symboles are normally
     wirrten in decreasing order. if a smaller symboles is written before a large one, the value of the samller symbole is negative.
    '''
    def intToRoman(self, num: int) -> str:
         val = [ 1000, 900, 500, 400,    100, 90, 50, 40,  10, 9, 5, 4, 1 ]
         syb = ["M", "CM", "D", "CD", "C", "XC", "L", "XL",  "X", "IX", "V", "IV", "I" ]
         roman_num = ''
         i = 0
         while  num > 0:
             for _ in range(num // val[i]):
                 roman_num += syb[i]
                 num -= val[i]
             i += 1
         return roman_num
    def int_To_Roman(self, num:int) -> str:
          lookup = [(1000, 'M'), (900, 'CM'), (500, 'D'), (400, 'CD'), (100, 'C'),  (90, 'XC'), (50, 'L'), (40, 'XL'), (10, 'X'), (9, 'IX'), (5, 'V'),  (4, 'IV'), (1, 'I'),]
          result = ''
          for (n, roman) in lookup:
               (d, num) = divmod(num, n)
               result += roman * d
          return result
        
class Solution:
   '''   
    Find all the subsets of a given set of integer 
     
   '''
   def subsets(self, nums:List[int]) -> List[List[int]]:
        output = [[]]
        for num in nums:
            new_output = []
            for curr in output:
                 new_output += [curr + [num]]
            output += new_output
        return output
             
def ispalindrome(string):
     return string == string[::-1]    
def longestPalSubstr(str):
    n = len(s)
    #Edge Case
    if n <= 1 :
        return n
    state = [[0 for x in range(n)] for y in range(n)]
   
    #Base Case
    for i in range(n) :
        state[i][i] = True
   
    longestPalindromeLength=1
    longestPalindromeStart=0
   
    for i in range(n-1,-1,-1) :
        for dist in range(1,n-i) :
            j = i + dist
            if dist == 1 and s[i] == s[j] :
                state[i][j] = True
            elif dist != 1 and s[i] == s[j] :
                state[i][j] = state[i+1][j-1]
            if state[i][j] == True and j-i+1 > longestPalindromeLength :
                longestPalindromeLength = j - i + 1
                longestPalindromeStart = i
   
   
    return longestPalindromeLength      
def main() -> None: 
     '''Manin function '''
     nSmallest_nLargest()    
     arr = [1, 2, 3, 4, 5, 3, 2,2,3,2]
     print(highest_freq(arr))
     print(sum_digit(999))
     
     input = [[121, 6, 70 ,1010],[10, 25, 20, 40], [15, 45, 35, 30], [24, 29, 37, 48], [32, 33, 39, 50]]
     print(flat_2d_array(input))
     print(kthSmallest(flat_2d_array(input),7))
     
     maxElement = max_ele(flat_2d_array(input))
     print(maxElement)
     
     minElement = min_ele(flat_2d_array(input))
     print(minElement)
     
     T = "abacaabaccabacabaabb"
     P = "abacab"
     print(find_brute(T,P))  
     
     allSubstring = get_all_substring('ABABC')
     
     print(allSubstring)
     print("---------------------------------------------------------")
     for s in allSubstring:
         if ispalindrome(s):
            print(s)
     
     print(get_all_subsequences([1,2,3,4]))
if __name__ == "__main__":
   #main()
   sol = Solution()
   print(sol.subsets([1,2,3]))
   solRoman = SolutionRoman()
   print(solRoman.intToRoman(1994))
   print(solRoman.int_To_Roman(1994))



