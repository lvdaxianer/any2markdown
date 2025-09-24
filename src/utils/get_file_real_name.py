from  pathlib import Path
def do_get_file_real_name(file_path: str) -> str | None:
    """
    拿到真实的文件名称 eg: 111.md => 1111

    :param file_path: 文件path
    :returns: 文件真实的名称
    """

    try:
        path = Path(file_path)
        return path.stem
    except FileNotFoundError:
        return None

if __name__ == "__main__":
    print(do_get_file_real_name("111.md"))