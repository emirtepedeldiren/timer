import time
import sys

def timer(second):
    for i in range(second,0,-1):
        sys.stdout.write(f"\r{i}")
        sys.stdout.flush()
        time.sleep(1)

    sys.stdout.write("\r0\n")
    sys.stdout.flush()

second = int(input("How many seconds: "))
timer(second)
