
'''
def pi_sum(n):
   total= 0
   for k in range(n):
       total = total + (8 /((4 * k + 1)*(4*k + 3)))
   return total
'''
class summation:
    def __init__(self, value):
         self.value = value
        
    def sum_natural(self, n):
        total, k = 0, 1
        while k <= n:
            total, k = total + k, k +1
        return total
	    
    def sum_cubes(self, n):
       total, k = 0, 1
       while k <= n:
           total, k = total + k*k*k, k+1
       return total
       
    def sum_pi(self, n):
        total, k = 0, 1
        while k <= n:
            total, k = total + 8/((4 * k -3) * (4 * k -1)), k+1
        return total      


class FuncAsArg:
      def __init__(self, value):
          self.value = value
          
      def sumations(self, n, terms):
           total, k = 0, 1
           while k <= n:
                total, k = total + terms, k+1
           return total
       
      def identity(self, x):
           return x
       
      def cubs(self,x):
           return x*x*x
        
      def pi_term(self, x):
           return 8/((4*x - 3) * (4*x -1))
           
      def sum_natural(self, n):
            return summations(n, identity)
         
      def sum_cubes(self, n):
            return summations(n, cubs)
           
      def sum_pi(self, n):
            return summations(n, pi_term)
'''
class Recursive:
     def __init__(self, n):
          self.n = n
     def harmonic(self, x)
         if n <= 1:
           return n
         else:
             return harmonic(1/n) + harmonic(1/(n+1)
'''
def harmonic(n):
      total, k = 0, 1
      while k <= n:
         total, k = total + 1/k, k+1
      return total   
              
def sum_funcAsArg():
    k = 1000
    s = FuncAsArg(k)
                  
def sum_fun():
   k = 1000
 
   s = summation(k)
   print(s.sum_natural(k))
   print(s.sum_cubes(k))
   print(s.sum_pi(k))  
    # print(f' value of pi is = {pi_sum(k)}')
   
def main():
   sum_fun()
   print(harmonic(300000000))
   
   
if __name__ == "__main__":
    main()   
   
      	 
