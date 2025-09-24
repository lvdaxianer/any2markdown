from . import is_file
from pathlib import Path

def read_dir_list(file_path: str) -> list[str]:
    """
    读取目录结构 list

    :param file_path: 文件地址
    :return: 目录结构列表
    """

    if is_file(file_path):
        return [file_path]

    path = Path(file_path)
    lists = [str(item) for item in list(path.iterdir()) if item.is_file()]
    return lists