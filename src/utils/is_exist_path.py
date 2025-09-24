from pathlib import Path

def do_is_exist_path(url: str) -> bool:
    """
    文件path是否存在

    :param url: 文件 or 目录地址
    :returns: True 存在，反之 不存在
    """

    path = Path(url)
    try:
        return path.exists()
    except FileNotFoundError:
        return False