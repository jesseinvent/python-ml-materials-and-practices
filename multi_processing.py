import multiprocessing as mp
import time

def square_numbers():
    for i in range(5):
        time.sleep(1)
        print(f"Square: {i * i}")
        
def cube_numbers():
    for i in range(5):
        time.sleep(1.5)
        print(f"Cube: {i * i * i}")
        

if __name__=="__main__":   
    ## Create 2 processes
    p1 = mp.Process(target=square_numbers)
    p2 = mp.Process(target=cube_numbers)

    t = time.time()        

    ## Start processed
    p1.start()
    p2.start()

    ## Wait for processed to complete
    p1.join()
    p2.join()

    finishedTime = time.time() - t

    print(finishedTime)