import os
import re

# 提取路径并按末尾数字排序
def extract_number(path):
    # 移除扩展名
    filename = os.path.basename(path).split('.')[0]
    # 批量末尾的数字
    match = re.search(r'(\d+)$', filename)
    return int(match.group()) if match else 0

def dir_sorted(dir_list: list[str]) -> list[str]:
    """实现目录排序"""

    # 处理日志行
    return sorted(
        dir_list,
        key=lambda line: extract_number(line.split(' - ')[-1].strip())
    )