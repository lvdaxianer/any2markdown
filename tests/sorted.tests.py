import os
import re

# 示例日志行列表（替换为实际读取的日志行）
log_lines = [
    "/uinnova/deploy/py-server/output/to_images/file_2226_1753845968881/37cb83ed-668b-4315-a5b5-e23cb4584464-3.jpg",
    "/uinnova/deploy/py-server/output/to_images/file_2226_1753845968881/37cb83ed-668b-4315-a5b5-e23cb4584464-2.jpg",
    "/uinnova/deploy/py-server/output/to_images/file_2226_1753845968881/37cb83ed-668b-4315-a5b5-e23cb4584464-10.jpg",
    "/uinnova/deploy/py-server/output/to_images/file_2226_1753845968881/37cb83ed-668b-4315-a5b5-e23cb4584464-1.jpg"
]

# 提取路径并按末尾数字排序
def extract_number(path):
    filename = os.path.basename(path).split('.')[0]  # 移除扩展名
    match = re.search(r'(\d+)$', filename)  # 匹配末尾的数字
    return int(match.group()) if match else 0

# 处理日志行
sorted_lines = sorted(
    log_lines,
    key=lambda line: extract_number(line.split(' - ')[-1].strip())
)

# 输出排序结果
for line in sorted_lines:
    print(line)