from enum import Enum
from pathlib import Path

"""
表示 能解析文档的类型

Author:
    lvdaxianer
"""
class ParserTypeModel(Enum):
    md = "md"
    txt = "txt"
    pdf = "pdf"
    docx = "docx"
    doc = "doc"
    png = "png"
    jpg = "jpg"
    jpeg = "jpeg"

    @classmethod
    def contains_suffix(cls, path_str: str) -> bool:
        """检查路径后缀是否支持"""
        # 提取后缀名
        if '.' not in path_str:
            suffix = path_str.lower()
        elif path_str.startswith('.'):
            suffix = path_str[1:].lower()
        else:
            suffix = Path(path_str).suffix.lstrip('.').lower()

        # 检查后缀是否在支持列表中
        return any(suffix == member.value for member in cls)

    @staticmethod
    def all_values():
        """
        拿到枚举类型的所有值

        :return: 拿到value值，以数组的形式返回
        """

        value_lists = []
        for l in ParserTypeModel:
            value_lists.append(l.value)
        return value_lists

    """
    通过字符串 code 转换为 枚举类型

    Author:
        lvdaxianer
    
    Args:
        value: 具体的 value 的值
    """
    @classmethod
    def from_value(cls, value: str) -> "ParserTypeModel":
        for status in cls:
            if status.value == value:
                return status
        raise ValueError(f"Invalid status: {value}")