from langchain.tools import tool
from src.utils import get_text
from typing import Union

@tool
def do_markdown_to_markdown_tool(file_path: str) -> Union[str, None]:
    """
    markdown 相关的处理工具

    :param file_path: 文件路径
    """
    return get_text(file_path=file_path)