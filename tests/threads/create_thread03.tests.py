from concurrent.futures import ThreadPoolExecutor
import time

def worker(num):
    time.sleep(num)
    print(f"Worker: {num}")

# 使用with语句管理线程池
with ThreadPoolExecutor(max_workers=3) as executor:
    # 提交任务
    for i in range(5):
        executor.submit(worker, i)
    # with语句结束时会等待所有线程完成

print("main exec")
# 或者手动管理
# executor = ThreadPoolExecutor(max_workers=3)
# for i in range(5):
#     executor.submit(worker, i)
# executor.shutdown(wait=True)  # 等待所有线程完成