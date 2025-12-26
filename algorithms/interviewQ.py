

def tic_tac_toe(m:list[int]):
    n = 3 #len(m)
    
    for i in range(n):        
        s_row, s_col = 0, 0
        for j in range(n):
           s_row += m[i][j]
           s_col += m[j][i]
           
    print(s_row)
    print(s_col)       
           
def arr2D():
    row, col = 5, 5
    arr = [[0]*col]*row
    print('Creating List/array of 2D using Native Method \n', arr)
    
    matrix = [[1, 2, 3], [4, 5, 6 ], [7, 8,  9 ]]
    
    col_1 = [ col for col in matrix ]
    print(col_1) 
    
    row_1 = [row[1] for row in matrix]
    print(row_1)
    diag1 = [matrix[i][i] for i in range(len(matrix))]
    print(diag1)
    
    diag2 = [matrix[i][len(matrix)-1-i] for i in range(len(matrix))]
    print(diag2)
    
    
    arr1 = [[0 for i in range(col)] for j in range(row)]
    print('Creating 2D  List/Array using list comprehension \n', arr1)
    
    rows = [matrix[j][i] for i in range(3) for j in range(3)]
    
    print(rows)
def sortVersionList(VList:list[str]) -> list[str]:
     
     matrix = []
     sList = []
     
     for ele in VList:
         a, b, c = ele.split('.')
         matrix.append[int(a), int(b), int(c)]
         
         sorted(matix)
         
     for l in matrix:
         sList = '.'.join(str(l))
     
     return sList
         
         
         
def main():
    lst = ["1.1.1", "1.0.0", "2.0.0", "1.1.2"]
    #print(sortVersionList(lst))
    lst1 = [[1, 0, 1], [0, 0 , 0], [0, 0, 1]]
    tic_tac_toe(lst1)
    arr2D()
    
    
if __name__ == "__main__":
     main()

         
           
