"""
If more process try to change or access same item then we ,
have something called mutex comes into picture. It is like a lock.
If one process gets the mutex then other process can't touch that variable.
Then other can access after completing the previous process mutex to avoid race conditions.
"""

from multiprocessing import Process
import time

def crunch_number():
    print(f"Started the count process...")
    count=0
    for _ in range(100_000_000):
        count+=1
    print(f"Ended the conut proccess...")

if __name__ == "__main__":
    start = time.time()

    p1=Process(target=crunch_number)
    p2=Process(target=crunch_number)

    p1.start()
    p2.start()

    p1.join()
    p2.join()

    end = time.time()

    print(f"total time taken {end - start:.2f}s")
