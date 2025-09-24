#模型下载
from modelscope import snapshot_download
cache_dir = r"E:\my_project\any-to-markdown-py\models"
result = model_dir = snapshot_download('nanonets/Nanonets-OCR-s', cache_dir=cache_dir)
print(f"result: {result}")