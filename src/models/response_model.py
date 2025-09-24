from dataclasses import dataclass
from typing import Any

@dataclass
class ResponseModel:
    """
    Response model 响应模块
    """

    code: int
    message: str
    status: bool
    data: Any

    @staticmethod
    def ok(data: Any) -> 'ResponseModel':
        """
        表示响应结果是成功的

        :param data: 响应成功的data
        :return: ResponseModel
        """

        return ResponseModel(code=200, status=True, data=data, message="")

    @staticmethod
    def fail ( message: str ) -> 'ResponseModel' :
        """
        响应的结果表示失败

        :param message: 错误的消息
        :return: ResponseModel
        """

        return ResponseModel ( code = 200 , status = False , data = "" , message = message )
