import threading

class MyThread(threading.Thread):
    def __init__(self, num):
        super().__init__()
        self.num = num

    def run(self):
        print(f"Worker: {self.num}")

threads = []
for i in range(5):
    t = MyThread(i)
    threads.append(t)
    t.start()

for t in threads:
    t.join()