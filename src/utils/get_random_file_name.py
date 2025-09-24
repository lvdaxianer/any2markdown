import random
import time

def do_get_random_file_name() -> str:
    """
    获取随机的文件名称

    :returns: 文件名称
    """

    return f"file_{int(random.random() * 10000)}_{int(time.time()*1000)}"