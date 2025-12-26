
class grid(object):
    def __init__(self, data):
        self.data = data
    def matrixFun(self):
        diag1 = []
        diag2 = []
        for i in range(len(self.data)):
            sum_col = 0
            sum_row = 0
            for j in range(len(self.data[0])):
                sum_col += self.data[j][i]
                sum_row += self.data[i][j]
                if i == j:
                    diag1.append(self.data[i][j])
                    print(self.data[i][j])
            diag2.append(self.data[i][len(self.data) - i - 1])
            print(diag2)
            print(f'\nsum of colums : {i} : {sum_col}')
            print(f'\nsum of rows : {i} : {sum_row}')



def main():
    data = [[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12], [12, 13, 14, 15]]
    for x in data:
        print(x)
    row = [sum(row) for row in data]
    cols = []
    for i in range(len(data[0])):
        cols.append(sum([col[i] for col in data]))
    print(f'cols list : {cols}')
    col = [(data[j][i]) for i in range(4) for j in range(4)]
    
    print(f'\nrow : {row}')
    print(f'\ncol : {col}')
    g = grid(data)
    g.matrixFun()


if __name__ == '__main__':
    
    main()


