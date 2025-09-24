from pydantic import BaseModel
from abc import ABC, abstractmethod
from typing import Union

"""
这是 基础解析器

Author:
    lvdaxianer
"""
class BaseParser(BaseModel, ABC):
    file_path: str
    token: str

    """
    待 实现的抽象方法
            
    Author:
        lvdaxianer
    """
    @abstractmethod
    def parser(self) -> Union[str, None]:
        pass