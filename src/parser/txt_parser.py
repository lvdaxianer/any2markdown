from .base_parser import BaseParser
from src.tools import txt_to_markdown_tool
from typing import  Union
from src.decorator import proxy_parser


class TxtParser(BaseParser):
    """
    这是 txt 解析器
    """

    @proxy_parser
    def parser(self) -> Union[str, None]:
        """
        txt 解析器

        :return: 返回 txt 内容，该内容被大模型汇总过
        """
        return txt_to_markdown_tool.invoke({"input_data": self.file_path})