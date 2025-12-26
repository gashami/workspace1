import threading
import time




exitFlag = 0
class myThread(threading.Thread):
      def __init__(self, threadID, name, counter):
            threading.Thread.__init__(self)
            self.threadID = threadID
            self.name = name
            self.counter = counter
      def run(self):
            print('Starting ' + self.name)
            print_time(self.name, 5, self.counter)
            print('Exiting ' + self.name)
            
            
def print_time(threadName, counter, delay):
     while counter:
          if exitFlag:
              threadName.exit()
          time.sleep(delay)
          print("%s: %s" % (threadName, time.ctime(time.time())))
          counter -= 1
          
def myThreadTest():
    thread1 = myThread(1, "Thread-1", 1)
    thread2 = myThread(2, "Thread-2", 2)
def download_file(filename, duration):
    print(f'starting download, {filename}!')
    print('Current Thread Details: ', threading.current_thread())
    
    time.sleep(duration)
    print(f'finished download, {filename}!')

def first_thread_func():
     #CReate thread object   
    thread_1 = threading.Thread(target = download_file, args = ("file1.txt" ,2))
    thread_2 = threading.Thread(target = download_file, args= ("file2.txt", 4))

    #Start the thread
    thread_1.start()
    thread_2.start()

    #Wait for the thread complete
    thread_1.join()
    thread_2.join()
 
    print("Both complited")
    print('Main thead complited: ', threading.main_thread())


#declear lock
lock = threading.Lock()
deposit = 100

def add_profite(): #Function to add profite to the deposit
    global deposit
    for i in range(1000):
        lock.acquire() # method to acquire the lock
        deposit = int(deposit) + 100
        lock.release() # Function use to free acquired lock
def pay_bill(): #Function to deduct money from the deposit
    global deposit
    for i in range(1000):
        lock.acquire() # method to acquire the lock
        deposit = int( deposit)  - 10
        lock.release() # Function use to free acquired lock
def second_thread_func():
     #CReate thread object   
    thread_1 = threading.Thread(target = add_profite, args = ())
    thread_2 = threading.Thread(target = pay_bill, args= ())

    #Start the thread
    thread_1.start()
    thread_2.start()

    #Wait for the thread complete
    thread_1.join()
    thread_2.join()  
    print('Deposit value %s : ' % (deposit))
    
def main():
   first_thread_func()
   second_thread_func()


if __name__ == "__main__":
     main()
