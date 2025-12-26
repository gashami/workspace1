import heapq
from queue import PriorityQueue

#q = PriorityQueue()
pq = []

heapq.heappush(pq, ('A', 0))
heapq.heappush(pq, ('B', 1))
heapq.heappush(pq, ('C', 4))
heapq.heappush(pq, ('A', 1))
heapq.heappush(pq, ('C', 2))
heapq.heappush(pq, ('D', 5))
heapq.heappush(pq, ('A', 4))
heapq.heappush(pq, ('B', 2))
heapq.heappush(pq, ('D', 1))
heapq.heappush(pq, ('B', 5))
heapq.heappush(pq, ('C', 1))

print(pq)




