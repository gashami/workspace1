
class looptest(object):
    #def __init__(sel_
    def for_loop(self, n: int) -> int:
        sum = 0
        for i in range(1, n + 1):
            sum += i
        return sum
    def while_loop(self, n: int) -> int:
        sum = 0
        i = 1
        while i <= n:
            sum += i
            i += 1
        return sum  
    def while_loop1(self, n: int) -> int:
        sum = 0
        i = 1
        while i <= n:
            sum += i
            print(f'value of i: {i} == {sum}')
            i += 1
            i *= 2
        return sum
    def nested_for_loop(self, n: int) -> int:
        sum = " "
        for i in range(1, n + 1):
            for j in range(1, n + 1):
               sum += f"({i}, {j})"
        return sum

    def recu(self, n: int) -> int:
        if n <= 2:
            return n
        else:
            return self.recu(n - 1) + self.recu(n - 2)
            
    def slice_fun(self, ls: list) -> list:
        print('---------slice-----------')
        x = slice(1, 101, 2)
        print(ls[x])
        x1 = slice(100,0,-2)
        print(ls[x1])
        print(ls[::-2])
        print(ls[-10:-1:1])
        print(ls[-1:-10:-1])
        print(ls[90:100:2])

        print(ls[-2:0:-1])
        print(ls[1:-1])
        print('----------end slice---------')

    def init_grid(self):
        matrix = [[0 for i in range(6)] for j in range(6)]        
        matrix[0][0] = 1
        for row in matrix:
            print(row)

        lst = [[i * (j + i) for i in range(1, 6)] for j in range(1, 6)]
        for x in lst:
            print(x)
            
    def looping(self):
        l1 = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
        l2 = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j']
        for a, b in zip(l1, l2):
            print(f'{a}: {b}')
        for ind, val in enumerate(l2):
            print(f'{ind}: {val}')
          


def main():
    loopFun = looptest()
    print(loopFun.for_loop(1000))
    print(loopFun.while_loop(1000))
    print(loopFun.while_loop1(1000))
    print(loopFun.nested_for_loop(5))
    x = [i for i in range(1,101)]
    loopFun.slice_fun(x)
    loopFun.init_grid()
    print(loopFun.recu(4))

    loopFun.looping()
if __name__ == '__main__':
    main()