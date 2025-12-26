
class twoPointAlgo(object):
    def __init__(self, data):
        self.data = data

    def FilpData(self):
        left = 0
        right = len(self.data) - 1

        while left < right:
            self.data[left], self.data[right] = self.data[right], self.data[left]
            left += 1
            right -= 1
        return self.data
    
    def twosum(self):
        for i in range(len(self.data)):
            for j in range(i + 1, len(self.data)):
                pass
                
                print([self.data[i], self.data[j], self.data[i] + self.data[j]])
        print('-----------------------------------------------------------------------------')
    
    def k_rotate(self):
        k = 5
        temp = [0] * len(self.data)
        for i in range(len(self.data)):
            temp[i] = self.data[(i + k) % len(self.data)]
        print(temp)
        
    def slidingWin(self):
        k = 3
        for i in range(len(self.data) - k):
            print(self.data[i:k + i])
    def var_SlidingWin(self):
        max_sum= 0
        for i in range(len(self.data)):
            sum = 0
            for j in range(i, len(self.data)):
                sum += self.data[j]
            max_sum = max(max_sum, sum)
            print(max_sum)
        return max_sum
    '''
    def VarSlidingWin(self):
        left, right = 0, 0
        length = 0
        num = 10
        sum = self.data[right]
        while (right < len(self.data)):
            if sum < num):
    '''

def main():
    data = [1, 2, 3, 4, 5, 6, 7, 8, 9]
    data1 = [3, 1, -6, 8, -2, 7]
    list = ['a', 'e', 'i', 'o', 'u']
    tpa1 = twoPointAlgo(data1)
    tpa1.twosum()
    tpa1.k_rotate()
    tpa1.slidingWin()
    print(tpa1.var_SlidingWin())

    print(tpa1.FilpData())
    tpa2 = twoPointAlgo(list)
    print(tpa2.FilpData())
    
   

if __name__ == "__main__":
    main()
