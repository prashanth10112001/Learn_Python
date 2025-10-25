"""
1) Concurreny => multiple tasks at once, switching at tasks
    -> Threading , Thread , asyncio

2) Parallelsim => multiple tasks at the same exact time
    -> But it also has cons like if one process is busy then all should wiat till it completes , onlyc then can you return.
    -> multiprocessing , process , concurrent features, processPoolExecutor
"""



# ------------------ Multi processing ------------------
print("\n----------- Multi processing ------------------\n")

from multiprocessing import Process
import time

def brew_chai(name):
    print(f"Start of {name} chai brewing")
    time.sleep(3)
    print(f"End of {name} chai brewing")

if __name__ == "__main__":
    chai_makers = [
        Process(target=brew_chai,args=(f"Chai Maker #{i+1}",))
        for i in range(3)
    ]

    # start all process
    for p in chai_makers:
        p.start()

    # wait for all to complete
    for p in chai_makers:
        p.join()

    print(f"All chai are served")