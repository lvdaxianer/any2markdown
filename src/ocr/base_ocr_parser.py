from pydantic import Field
from typing import Optional, Any
from abc import ABC, abstractmethod
from src.error import EmptyStrError
from src.utils import do_get_file_real_name

class BaseOCRParser(ABC):
    """
    base ocr 解析
    """

    command: list[str] = Field(default = [], description = "执行的脚本")
    resource: str = Field(default = "", description = "表示解析的资源")
    cwd: Optional[str] = Field(default = "", description = "脚本执行的的工作空间")
    cur_env: Optional[dict[str, str]] = Field(default = "", description = "环境变量")
    token: Optional[str] = Field(default="", description="用户请求的token")

    ## 资源名称(不包括后缀)
    resource_name: str

    def __init__(self, command: list[str], resource: str, cwd: str, cur_env = dict(), token = ""):
        """
        构造方法

        :param command: 执行的命令
        :param resource: 解析的资源
        :param cwd: 工作空间
        :param cur_env: 环境变量
        """

        if not resource:
            raise EmptyStrError(f"field[resource] is empty")
        if not cwd:
            raise EmptyStrError(f"field[cwd] is empty")

        self.command = command
        self.cwd = cwd
        self.resource = resource
        self.cur_env = cur_env
        self.token = token


        self.resource_name = do_get_file_real_name(resource)


    @abstractmethod
    def parse( self ) -> Any:
        pass