import os
fd = os.open("/dev/pts/2", os.O_RDONLY)
while True:
    data = os.read(fd, 64)
    if not data:
        break
    print(data.decode("utf-8", errors="replace"), end="")
