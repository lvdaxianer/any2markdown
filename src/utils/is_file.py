from pathlib import Path

def do_is_file(path: str) -> bool:
    """
    判断是否为文件

    :param path: 文件path
    :return: bool 是否为文件
    """

    try:
        path_instance = Path(path)
        return path_instance.is_file()
    except FileNotFoundError:
        return False;