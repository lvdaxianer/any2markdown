from loguru import logger

def get_text(file_path: str) -> str | None:
    """
    获取文档文件的内容

    :param file_path: 文件 path
    :returns: str 读取到内容，None 读取失败
    """

    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            ## 单行文件读
            lines = file.readlines()
            return '\n'.join(lines)
    except FileNotFoundError as e:
        logger.error(e)
        ## 异常的话，直接返回空的字符串
        return None