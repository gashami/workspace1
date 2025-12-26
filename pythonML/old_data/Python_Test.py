import joblib as jl
from inspect import getmembers, isfunction
import numpy
import random

import sys, os


class GeneralPurpose:
    def __init__(self) -> None:
        pass
    def moduleListing(self):
        pass
    def randomGenerator(self):
        numlist1 = [random.random() for i in range(100)]
        print(numlist1)
        numlist2 = [random.randint(1, 10) for i in range(100)]
        print(numlist2)
        numList = []
        for i in range(100):
           
           #num = random.random()
           #numList.append(num * 100)
           #num= random.randint(1, 100)
           #numList.append(num)

           num = random.randrange(1, 101, 3)
           numList.append(num)
        print(random.choice(numList))
        
        print(numList)

        random.shuffle(numList)
        print(numList)


from functools import reduce
def map_filter_reduce():
    '''
      Interview question
      1. map, filter and reduce function


     '''
    num = [1, 2, 3, 4, 5]
    square = map(lambda x:x**2, num)
    print(square)

    even_num = filter(lambda x:x%2==0, num)
    print(even_num)

    #from functools
    sum_num = reduce(lambda x,y:x + y, num)
    print(sum_num)


'''
 #print(jl.__all__)
 #print(jl.__file__)
 moduleList_joblib = dir(jl)
 #List all Functions of python module
 for listModule1 in moduleList_joblib:
     print(listModule1)

 moduleList_numpy = [module_list for module_list in getmembers(numpy) if isfunction(module_list[1])]
 for listModule2 in moduleList_numpy:
     print(listModule2)
'''

def main():
    '''
    gp = GeneralPurpose()
    gp.randomGenerator()
    print(sys.maxsize, bin(sys.maxsize), hex(sys.maxsize))
    print(sys.float_info.max)
    '''
    map_filter_reduce()
    print(map_filter_reduce.__doc__)


if __name__ == '__main__':
    main()