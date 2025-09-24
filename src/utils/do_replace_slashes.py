import re

def replace_slashes(text: str) -> str:
    """
    替换 多个/ 为单个

    Args:
        text: 文本内容

    Returns: 返回内容

    """

    return re.sub(r'/{2,}', '/', text)