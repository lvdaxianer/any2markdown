from .base_parser import BaseParser
from src.tools import markdown_to_markdown_tool
from src.decorator import proxy_parser
from src.utils import do_print_parser_log
from typing import Union

class MarkdownParser(BaseParser):
    """
    markdown 解析器
    """

    @proxy_parser
    def parser(self) -> Union[str, None]:
        """
        markdown 解析器 parser方法

        returns: 返回实际的markdown内容
        """

        do_print_parser_log(MarkdownParser.__name__, self.file_path)
        return markdown_to_markdown_tool.invoke({"file_path": self.file_path})