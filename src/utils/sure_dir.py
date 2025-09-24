from pathlib import Path

def do_sure_dir(dir_path: str) -> bool:
    """
    确保 目录 一定存在

    :param dir_path: 文件目录
    :return: 文件是否创建成功
    """

    path = Path(dir_path)
    if not path.exists():
        try:
            path.mkdir(parents=True, exist_ok=True)
        except FileNotFoundError as e:
            return False

    return True