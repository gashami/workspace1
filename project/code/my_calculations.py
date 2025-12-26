import math
from collections import Counter

class Calculations:
    def __init__(self, a, b):
          self.a = a
          self.b = b
          
    def get_sum(self):
         return self.a + self.b
         
    def get_difference(self):
         return self.a - self.b
         
    def get_product(self):
         return self.a * self.b
         
    def get_quotient(self):
         if self.b == 0:
            raise ZeroDivisionError('Cannot divide by zero.')
         return self.a / self.b 
    
    def get_mean(self, data):
        return sum(data) / len(data)
    
    def get_media(self, data):
         n = len(data)
         index = n // 2
         if n % 2:
             return sorted(data)[index]
         return sum(sorted(data)[index - 1 : index + 1]) /2
     
    def get_mode(self, data):
        c = Counter(data)
        return [k for k, v in c.items() if v == c.most_common(1)[0][1] ] 
