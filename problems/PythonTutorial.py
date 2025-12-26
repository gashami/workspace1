import heapq

class priorityQueue:
    def __init__(self):
        pass
    def pqFun(self):
        data = [(0, 0, 0)]
        heapq.heappush(data, (11, 21, 31))
        heapq.heappush(data, (1, 1, 1))
        heapq.heappush(data, (2, 2, 2))
        heapq.heappush(data, (3,3,3))
        heapq.heappush(data, (4,4,4))
        print(data)
        print(heapq.nsmallest(2, data))
        print(heapq.nlargest(2, data))
        heapq.heapify(data)
        print(data)
        small = heapq.heappop(data)
        print(small)
        print(data)


class DictData:
    '''
        1. keys() - return all list of keys
        2. values() - return all list of values
        3. items() - return each item of dict as tuples in list
        4. update({key: values}) - update the dict with the item from a given argument
        5. len(dict)
        6. get(x) - accessing specific value of dict by refering key name. key like x
        7. pop(key) - remove specific key name
        8. popitem() - remove the lase inserted item
        9. del - removes the item with specific key


    '''    
    def __init__(self, data):
       self.data = data
    def dictFun(self):
        print('----------------------------------')
        for x in self.data:
            print(self.data[x])

        for x, y in self.data.items():
            print(x, y)

        print('----------------------------------')    
        print(self.data)
        print(self.data.keys())
        print(self.data.values())
        print(self.data.items())
        print(len(self.data))
        print(self.data.get('start_time'))
        print(self.data.pop('finish_time'))
        print(self.data.popitem())
                
class ListData:

    '''
        1. del - delete a list or item from list
        2. append(x) - append an item to list
        3. extend(iterable) - append a sequence to list
        4. insert(i, x) - add a item to a specific index
        5. pop[i] - remove a specifc index or last index if not specified the index
        6. remove(x) - remove specific item from list
        7. reverse - reverse the list
        8. sort or sorted - sort list
        9. slice(start: stop: steps) - slice out substing, sublist, subtuple using index
        10. count(x) - return the number of time x appears in the list
        11. copy - shallow copy of the list. similar to list[:]
        12. clear - remove all item from list

    '''
    def __init__(self, data):
        self.data = data
    def ListFun(self):
        print(self.data)
        
        del (self.data[1])
        print(self.data)
        
        self.data.append(100)
        print(self.data)

        self.data.extend([11, 22, 99])
        print(self.data)

        self.data.insert(1, 100000)
        print(self.data)

        x= self.data.pop()
        print(x)

        self.data.remove(100000)
        print(self.data)

        self.data.reverse()
        print(self.data)

        self.data.sort()
        print(self.data)

        c = self.data.count(22)
        print(c)
        print(self.data)

        d = self.data.copy()
        print(d)

        self.data.clear()
        print(self.data)
    def matrixFun(self):
        rows, cols = 6, 6
        matrix = [[i + j + 1 for i in range(cols)] for j in range(rows)]
        row_sum = [sum(rows) for rows in matrix]
        col_sum = [sum([row[i] for row in matrix]) for i in range(len(matrix[0]))]
        print('--------------------------')
        print(row_sum)
        print(col_sum)
        print('--------------------------')
        rdiag = []
        ldiag = []
        for i in range(rows):
            for j in range(cols):
                if i == j:
                    rdiag.append(matrix[i][j])
                if i == rows - 1 - j:
                    ldiag.append(matrix[i][j])
                print(matrix[i][j], end= ' ')
            print()
        print(matrix)
        print(rdiag)
        print(ldiag)

def listdata():
    data = [0, 1, 2, 3, 4, 5, 6, 7 ]
    ls = ListData(data)
    ls.ListFun()
    ls.matrixFun()
def dictdata():
    data = {
            'start_time' : [2, 6, 4, 10, 13, 7],
            'finish_time' : [5, 10, 8, 12, 14, 15],
            'activity' : ["Homework" , "Presentation" , "Term paper" , "Volleyball practice" , "Biology lecture" , "Hangout"]
        }
    dd = DictData(data)
    dd.dictFun()


'''
def StackData:
    
        1. append
        2. pop

    
    def __init__(self, data)
        self.data = data
    
    def stackFun(self):
        pass

'''
def applaypq():
    pq = priorityQueue()
    pq.pqFun()

def main():
    listdata()
    dictdata()
    applaypq()
    
if __name__ == '__main__':
    main()
        
        