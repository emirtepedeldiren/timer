import time #Geri sayarken aralardaki duraksama aralığı = time.sleep(duraksama)
import sys # sys.stdout.write satırı döngü değiştikçe başa alır. sys.stdout.flush() gelen değeri hemen ekrana yazdırır.

def geri_say(saniye):
    for i in range(saniye,0,-1):
        sys.stdout.write(f"\r{i}")
        sys.stdout.flush()
        time.sleep(1)

    sys.stdout.write("\r0\n")
    sys.stdout.flush()

saniye = int(input("Kaç saniye: "))
geri_say(saniye)
