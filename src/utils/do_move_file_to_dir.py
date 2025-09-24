import os
import shutil
from loguru import logger

def move_file_to_dir(file_path):
    """
    创建文件夹 && 移动文件

    Args:
        file_path: 文件地址

    Returns:
        返回具体的文件夹路径
    """

    dir_path = os.path.splitext(file_path)[0]
    try:
        # 创建文件夹
        os.makedirs(dir_path, exist_ok=True)
        new_file_path = os.path.join(dir_path, os.path.basename(file_path))

        # 尝试移动文件
        shutil.copyfile(file_path, new_file_path)
        # 直接返回 文件夹地址
        return dir_path
    except Exception as e:
        logger.error(f"Error: {e}")
        return None

if __name__ == '__main__':
    print(move_file_to_dir(r"E:\my_project\any2markdown\doc\222.pdf"))
    pass