
class pyTutorial:
    def __init__(self):
        pass
    def Dict_sort(self):
        data = {
            'start_time' : [2, 6, 4, 10, 13, 7],
            'finish_time' : [5, 10, 8, 12, 14, 15],
            'activity' : ["Homework" , "Presentation" , "Term paper" , "Volleyball practice" , "Biology lecture" , "Hangout"]
        }
        print(data)
        data2 = dict(sorted(data.items(), key=lambda item:item[1], reverse=True))
        print(data2)

def main():
    pt = pyTutorial()
    pt.Dict_sort()
    
if __name__ == '__main__':
    main()
        
        