# --------------Example - 1-------------------


# import threading
# import time

# def boil_milk():
#     print(f"Boilling milk..")
#     time.sleep(2)
#     print(f"milk boiled..")

# def toast_bun():
#     print(f"Toasting bun..")
#     time.sleep(2)
#     print(f"Bun toasted..")

# start = time.time()
# t1 = threading.Thread(target=boil_milk())
# t2 = threading.Thread(target=toast_bun())

# t1.start()
# t2.start()

# t1.join()
# t2.join()

# end = time.time()

# print(f"Breakfast is ready in {end - start:.2f} seconds")

# --------------Example - 2-------------------

# import threading
# import time

# def prepare_chai(type_,wait_time):
#     print(f"{type_} chai: brewing...")
#     time.sleep(wait_time)
#     print(f"{type_} chai: ready.")

# t1 = threading.Thread(target=prepare_chai,args=("masala",2))
# t2 = threading.Thread(target=prepare_chai,args=("ginger",3))

# t1.start()
# t2.start()

# t1.join()
# t2.join()


# --------------Example - 3-------------------

# import threading
# import time
# import requests

# def download(url):
#     print(f"starting download...")
#     res = requests.get(url)
#     print(f"Finished downloading from {url}, size: {len(res.content)} bytes")

# urls = [
#     "https://httpbin.org/image/jpeg",
#     "https://httpbin.org/image/png",
#     "https://httpbin.org/image/svg",
# ]

# start = time.time()

# threads = []

# for url in urls:
#     t = threading.Thread(target=download,args=(url,))
#     t.start()
#     threads.append(t)

# for t in threads:
#     t.join()

# end = time.time()

# print(f"All download done in {end - start:.2f}s")

# --------------Example - 4-------------------

# import threading

# counter =0 
# lock = threading.Lock()

# def increment():
#     global counter
#     for _ in range(100000):
#         with lock:
#             counter+=1

# threads = [ threading.Thread(target=increment) for _ in range(10)]
# [t.start() for t in threads]
# [t.join() for t in threads]

# print(f"Final counter: {counter}")

# --------------Example - 5-------------------

# Queue is implemented to solve for multiprocessing

# import threading
# import time

# def cpu_heavy():
#     print(f"Crunching some numbers....")
#     total = 0
#     for i in range(10**7):
#         total+=i
#     print("Done!!!")

# start = time.time()
# threads = [threading.Thread(target=cpu_heavy) for _ in range(2)]

# [t.start() for t in threads]
# [t.join() for t in threads]

# end = time.time()

# print(f"Time taken: {end - start:.2f}s")

# --------------Example - 6-------------------


from multiprocessing import Process
import time

def cpu_heavy():
    print(f"Crunching some numbers....")
    total = 0
    for i in range(10**8):
        total+=i
    print("Done!!!")

if __name__ == "__main__":
    start = time.time()
    processes = [Process(target=cpu_heavy) for _ in range(2)]

    [t.start() for t in processes]
    [t.join() for t in processes]

    end = time.time()

    print(f"Time taken: {end - start:.2f}s")

