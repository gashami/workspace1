

def pi_sum(n):
   total= 0
   for k in range(n):
       total = total + (8 /((4 * k + 1)*(4*k + 3)))
   return total
   
   
def main():
   k = 100000000
   print(f' value of pi is = {pi_sum(k)}')
   
   
if __name__ == "__main__":
    main()   
   
      
